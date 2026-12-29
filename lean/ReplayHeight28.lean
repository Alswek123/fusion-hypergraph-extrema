import Lean
import Lean.Replay

open Lean
set_option maxRecDepth 8192

/-- Re-add all local safe declarations to a kernel environment containing
only the external imports. The named statements are audited after replay. -/
def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  let ms := args.map String.toName
  let targets := ((← IO.FS.readFile "targets.txt").splitOn "\n").filterMap fun s =>
    if s.trim.isEmpty then none else some s.trim.toName
  if targets.isEmpty || ms.isEmpty then throw <| IO.userError "no local input"
  let mut deps : Array Import := #[]
  let mut additions : Std.HashMap Name ConstantInfo := {}
  let mut keep : Array CompactedRegion := #[]
  let mut skipped := 0
  for m in ms do
    let (data, region) ← readModuleData (System.FilePath.mk (toString m ++ ".olean"))
    keep := keep.push region
    for imp in data.imports do
      unless ms.contains imp.module do
        unless imp.module == `Init || imp.module == `Std || (`Mathlib).isPrefixOf imp.module do
          throw <| IO.userError s!"unexpected dependency {imp.module}"
        unless deps.any (fun i => i.module == imp.module) do
          deps := deps.push imp
    for c in data.constants do
      if c.isUnsafe || c.isPartial then
        skipped := skipped+1
      else
        match c with
        | .axiomInfo _ => throw <| IO.userError s!"local axiom {c.name}"
        | _ =>
          if additions.contains c.name then throw <| IO.userError s!"duplicate {c.name}"
          additions := additions.insert c.name c
  let env ← importModules deps {} (trustLevel := 0)
  for t in targets do
    if env.contains t then throw <| IO.userError s!"already present {t}"
  let checked ← Lean.Environment.replay additions env
  let ctx : Core.Context := {fileName := "",fileMap := .ofString ""}
  for t in targets do
    let some (.thmInfo _) := checked.find? t | throw <| IO.userError s!"missing {t}"
    let (ax,_) ← (Lean.collectAxioms t : CoreM (Array Name)).toIO ctx {env := checked}
    unless ax.all (fun a => [`propext,`Classical.choice,`Quot.sound].contains a) do
      throw <| IO.userError s!"unexpected axiom {ax}"
    IO.println s!"Replayed {t}: {ax}"
  IO.println s!"retained {keep.size} module regions"
  IO.println s!"REPLAY_PASS modules={ms.length} local-safe={additions.size} skipped-compiler-auxiliaries={skipped} targets={targets.length}"

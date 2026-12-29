"""Build both standalone lemmas and replay their safe declarations in a fresh kernel environment."""
from pathlib import Path
import argparse
import hashlib
import os
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
HASHES = {
    "Marks36.lean": "270ec534f874f4da2805bf2793c72b6b15bfb54d2adedc7b5c0f48d0a751b2f6",
    "F36Glue.lean": "27941d2cb003ef8df0ecaeb447786a3a37f1940aeff035f5da2b58eb09c59c36",
    "ReplayHeight28.lean": "1a6343478087f5adc2185546071611b71d83d9dc9154936b97633a21f499f441",
}
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
CLIENT = """import F36Glue\nimport Marks36

example {X : Type*} [Fintype X] [DecidableEq X] {k : ℕ} (H : Finset X → Prop)
    (hk : 3 ≤ k) (n : Fintype.card X = 2*k)
    (h : ∀ x : X,
      (∃ y : X, y ≠ x ∧ ∀ S : Finset X, S.card = k → x ∉ S → (H S ↔ y ∉ S)) ∨
      (∃ y z : X, y ≠ x ∧ z ≠ x ∧ y ≠ z ∧
        ∀ S : Finset X, S.card = k → x ∉ S → (H S ↔ (y ∈ S ↔ z ∈ S)))) :
    ∃ y z : X, y ≠ z ∧ ∀ S : Finset X, S.card = k → (H S ↔ (y ∈ S ↔ z ∈ S)) :=
  F36Glue.glue_univ hk n h

#print axioms F36Glue.glue_univ
#print axioms Marks36.marks_strict
"""


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def audit(text, targets):
    rows = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",text)
    require([name for name, _ in rows] == targets,text)
    for name, s in rows:
        ax = {a.strip() for a in s.split(",") if a.strip()}
        require(ax <= ALLOWED, name + " used " + s)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lean", type=Path, required=True)
    ap.add_argument("--mathlib", type=Path, required=True)
    ap.add_argument("--workdir", type=Path, default=ROOT)
    opts = ap.parse_args()
    lean = opts.lean.resolve()
    lib = opts.mathlib.resolve() / ".lake"
    paths = [lib / "build/lib/lean", *sorted((lib / "packages").glob("*/.lake/build/lib/lean"))]
    require((paths[0] / "Mathlib/Data/Fintype/Card.olean").is_file(), "Missing Mathlib")
    with tempfile.TemporaryDirectory(dir=opts.workdir.resolve(), prefix="f36-") as tmp:
        build = Path(tmp)
        env = os.environ.copy()
        env.update(TMP=tmp,TEMP=tmp,TMPDIR=tmp,LEAN_PATH=os.pathsep.join(map(str,[build,*paths])))

        def run(*args):
            p = subprocess.run([str(lean),*args],cwd=build,env=env,
                               capture_output=True,encoding="utf-8")
            log = p.stdout + p.stderr
            require(not p.returncode and not re.search(r"(?i)(warning:|error:|sorryAx|panic)",log),log)
            print(log.strip(),flush=True)
            return log

        require("version 4.19.0" in run("--version"),"Use Lean 4.19.0")
        for name, digest in HASHES.items():
            raw = (ROOT/name).read_bytes()
            require(hashlib.sha256(raw).hexdigest()==digest, name + " digest mismatch")
            print(name,"SHA256",digest,flush=True)
            (build/name).write_bytes(raw)
        src=(build/"F36Glue.lean").read_text(encoding="utf-8")
        require(not re.search(r"\b(sorry|admit|native_decide|axiom|unsafe)\b",src),"Prohibited source token")
        targets=re.findall(r"^#print axioms (\S+)",src,re.M)
        require(len(targets)==len(set(targets))==17,"Unexpected audit count")
        audit(run("-j1","-o","F36Glue.olean","F36Glue.lean"),targets)
        marks = (build/"Marks36.lean").read_text(encoding="utf-8")
        require(not re.search(r"\b(sorry|admit|native_decide|axiom|unsafe)\b",marks),"Prohibited source token")
        more = ["Marks36."+n for n in re.findall(r"^theorem (\S+)", marks, re.M)]
        require(len(more) == 12 and "Marks36.marks_strict" in more,"Missing marks statements")
        with (build/"Marks36.lean").open("a", encoding="utf-8") as f:
            f.write("\n"+"".join("#print axioms "+n+"\n" for n in more))
        audit(run("-j1","-o","Marks36.olean","Marks36.lean"),more)
        targets += more
        (build/"Client.lean").write_text(CLIENT,encoding="utf-8")
        audit(run("-j1","Client.lean"),["F36Glue.glue_univ","Marks36.marks_strict"])
        (build/"targets.txt").write_text("\n".join(targets)+"\n",encoding="utf-8")
        replay=run("-j1","-s","65536","--run","ReplayHeight28.lean","F36Glue","Marks36")
        require("REPLAY_PASS modules=2 " in replay and "targets=29" in replay,
                "Missing replay success marker")
        require(re.findall(r"^Replayed ([^:]+):",replay,re.M)==targets,"Incomplete replay")
        print("FUSION_LEMMAS_PASS modules=2 audits=29 clients=1",flush=True)


if __name__=="__main__":
    main()

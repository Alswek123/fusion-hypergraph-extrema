import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Nat.Choose.Basic

namespace Marks36

open Finset
variable {α : Type*} [DecidableEq α]

/-- A family of k-sets after projecting admissibility to nonunit columns.
The singleton exclusion and the directional restriction are used only
on intersections arising from members of the family. -/
structure Hyp (X B M : Finset α) (i : α) (k : ℕ) (H : Finset (Finset α)) : Prop where
  ground : X.card = 2 * k - 1
  anchor : i ∈ X
  absent : i ∉ B
  nonunits : B ⊆ X
  marks : M ⊆ B
  inside : ∀ R ∈ H, R ⊆ X
  uniform : ∀ R ∈ H, R.card = k
  nonsingleton : ∀ R ∈ H, (R ∩ B).card ≠ 1
  directional : ∀ R ∈ H, ∀ S ∈ H,
    ((R ∩ B) \ (S ∩ B)) ⊆ M → ((R ∩ B) \ (S ∩ B)).card ≠ 1

def outside (X M : Finset α) (i : α) := X \ insert i M

def layers₂ (D : Finset α) (k : ℕ) :=
  ((D.powersetCard k ∪ D.powersetCard (k-1)) ∪ D.powersetCard (k-2)) ∪
    D.powersetCard (k-3)

def layers₃ (D : Finset α) (k : ℕ) := layers₂ D k ∪ D.powersetCard (k-4)

theorem two_layer_identity {k : ℕ} (hk : 4 ≤ k) :
    (2*k-4).choose k + (2*k-4).choose (k-1) + (2*k-4).choose (k-2) +
      (2*k-4).choose (k-3) = (2*k-2).choose k := by
  have sym := Nat.choose_symm (n := 2*k-4) (k := k-1) (by omega)
  rw [show 2*k-4-(k-1) = k-3 by omega] at sym
  have p₀ := Nat.choose_succ_succ (2*k-3) (k-1)
  have p₁ := Nat.choose_succ_succ (2*k-4) (k-1)
  have p₂ := Nat.choose_succ_succ (2*k-4) (k-2)
  rw [show (2*k-3).succ = 2*k-2 by omega, show (k-1).succ = k by omega] at p₀
  rw [show (2*k-4).succ = 2*k-3 by omega, show (k-1).succ = k by omega] at p₁
  rw [show (2*k-4).succ = 2*k-3 by omega, show (k-2).succ = k-1 by omega] at p₂
  omega

theorem three_layer_identity {k : ℕ} (hk : 4 ≤ k) :
    (2*k-5).choose k + (2*k-5).choose (k-1) + (2*k-5).choose (k-2) +
      (2*k-5).choose (k-3) + (2*k-5).choose (k-4) +
      (2*k-5).choose (k-1) + 2 * (2*k-5).choose (k-2) = (2*k-2).choose k := by
  have sym := Nat.choose_symm (n := 2*k-5) (k := k-2) (by omega)
  rw [show 2*k-5-(k-2) = k-3 by omega] at sym
  have recu := two_layer_identity hk
  have p₀ := Nat.choose_succ_succ (2*k-5) (k-1)
  have p₁ := Nat.choose_succ_succ (2*k-5) (k-2)
  have p₂ := Nat.choose_succ_succ (2*k-5) (k-3)
  have p₃ := Nat.choose_succ_succ (2*k-5) (k-4)
  rw [show (2*k-5).succ = 2*k-4 by omega, show (k-1).succ = k by omega] at p₀
  rw [show (2*k-5).succ = 2*k-4 by omega, show (k-2).succ = k-1 by omega] at p₁
  rw [show (2*k-5).succ = 2*k-4 by omega, show (k-3).succ = k-2 by omega] at p₂
  rw [show (2*k-5).succ = 2*k-4 by omega, show (k-4).succ = k-3 by omega] at p₃
  omega

theorem card_layers₂ (D : Finset α) (k : ℕ) :
    (layers₂ D k).card ≤ D.card.choose k + D.card.choose (k-1) +
      D.card.choose (k-2) + D.card.choose (k-3) := by
  unfold layers₂
  simp only [← Finset.card_powersetCard]
  exact (card_union_le _ _).trans <| Nat.add_le_add
    ((card_union_le _ _).trans (Nat.add_le_add (card_union_le _ _) le_rfl)) le_rfl

theorem card_layers₃ (D : Finset α) (k : ℕ) :
    (layers₃ D k).card ≤ D.card.choose k + D.card.choose (k-1) +
      D.card.choose (k-2) + D.card.choose (k-3) + D.card.choose (k-4) := by
  unfold layers₃
  apply (card_union_le _ _).trans
  rw [card_powersetCard]
  exact Nat.add_le_add (card_layers₂ D k) le_rfl

variable {X B M : Finset α} {i : α} {k : ℕ} {H : Finset (Finset α)}

theorem card_outside (h : Hyp X B M i k H) :
    (outside X M i).card = 2*k-1-(M.card+1) := by
  have sub : insert i M ⊆ X := by
    intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · exact h.anchor
    exact h.nonunits (h.marks hx)
  have h₀ : i ∉ M := fun hi => h.absent (h.marks hi)
  rw [outside, card_sdiff sub, h.ground, card_insert_of_not_mem h₀]

private theorem projection_bounds (h : Hyp X B M i k H)
    {R : Finset α} (hR : R ∈ H) :
    (R ∩ outside X M i).card ≤ k ∧
      k ≤ (R ∩ outside X M i).card + (M.card+1) := by
  have sub : R \ outside X M i ⊆ insert i M := by
    intro x hx
    obtain ⟨hx, hn⟩ := mem_sdiff.mp hx
    exact by_contra fun hc => hn (mem_sdiff.mpr ⟨h.inside R hR hx, hc⟩)
  have big := (card_le_card sub).trans (card_insert_le i M)
  have both := card_sdiff_add_card_inter R (outside X M i)
  rw [h.uniform R hR] at both
  omega

private theorem diff_marked (h : Hyp X B M i k H)
    {R S : Finset α} (hR : R ∈ H)
    (e : R ∩ outside X M i = S ∩ outside X M i) :
    R \ S ⊆ insert i M ∧ (R ∩ B) \ (S ∩ B) ⊆ M ∧
      R \ S ⊆ insert i ((R ∩ B) \ (S ∩ B)) := by
  have sub : R \ S ⊆ insert i M := by
    intro x hx
    obtain ⟨hx, hn⟩ := mem_sdiff.mp hx
    by_contra hc
    have hx' : x ∈ R ∩ outside X M i :=
      mem_inter.mpr ⟨hx, mem_sdiff.mpr ⟨h.inside R hR hx,hc⟩⟩
    rw [e] at hx'
    exact hn (mem_inter.mp hx').1
  refine ⟨sub, ?_, ?_⟩
  · intro x hx
    obtain ⟨hx, hn⟩ := mem_sdiff.mp hx
    obtain ⟨xr, xb⟩ := mem_inter.mp hx
    have hxs : x ∉ S := fun xs => hn (mem_inter.mpr ⟨xs,xb⟩)
    rcases mem_insert.mp (sub (mem_sdiff.mpr ⟨xr,hxs⟩)) with rfl | xm
    · exact (h.absent xb).elim
    exact xm
  · intro x hx
    rcases mem_insert.mp (sub hx) with xi | xm
    · exact mem_insert.mpr (Or.inl xi)
    obtain ⟨xr, xs⟩ := mem_sdiff.mp hx
    exact mem_insert.mpr <| Or.inr <| mem_sdiff.mpr
      ⟨mem_inter.mpr ⟨xr,h.marks xm⟩, fun hs => xs (mem_inter.mp hs).1⟩

/-- With two or three marked columns and the anchor hidden,
the visible set determines the entire edge. -/
theorem projection_injective (h : Hyp X B M i k H) (hm : M.card ≤ 3) :
    Set.InjOn (fun R => R ∩ outside X M i) (H : Set (Finset α)) := by
  intro R hR S hS e
  obtain ⟨_, rs', rs''⟩ := diff_marked h hR e
  obtain ⟨_, sr', sr''⟩ := diff_marked h hS e.symm
  have dir := h.directional R hR S hS rs'
  have dir' := h.directional S hS R hR sr'
  have disj : Disjoint ((R ∩ B) \ (S ∩ B)) ((S ∩ B) \ (R ∩ B)) := by
    rw [disjoint_left]
    exact fun _ hx hy => (mem_sdiff.mp hx).2 (mem_sdiff.mp hy).1
  have tot := card_le_card (union_subset rs' sr')
  rw [card_union_of_disjoint disj] at tot
  have bounded (P Q : Finset α) : ((P ∩ B) \ (Q ∩ B)).card ≤ (P \ Q).card := by
    apply card_le_card
    intro x hx
    obtain ⟨hx, hn⟩ := mem_sdiff.mp hx
    obtain ⟨xp, xb⟩ := mem_inter.mp hx
    exact mem_sdiff.mpr ⟨xp, fun xq => hn (mem_inter.mpr ⟨xq, xb⟩)⟩
  have w₁ := bounded R S
  have w₂ := bounded S R
  have v₁ := (card_le_card rs'').trans (card_insert_le i _)
  have v₂ := (card_le_card sr'').trans (card_insert_le i _)
  have c₁ := card_sdiff_add_card_inter R S
  have c₂ := card_sdiff_add_card_inter S R
  rw [inter_comm S R] at c₂
  have e₁ := h.uniform R hR
  have e₂ := h.uniform S hS
  by_contra ne
  have notsub : ¬ R ⊆ S := fun sub => ne (eq_of_subset_of_card_le sub (by omega))
  have pos := card_pos.mpr (sdiff_nonempty.mpr notsub)
  have one : (R \ S).card ≤ ((R ∩ B) \ (S ∩ B)).card ∨
      (S \ R).card ≤ ((S ∩ B) \ (R ∩ B)).card := by
    by_cases hi : i ∈ R
    · right
      apply card_le_card
      intro x hx
      rcases mem_insert.mp (sr'' hx) with rfl | h'
      · exact ((mem_sdiff.mp hx).2 hi).elim
      exact h'
    · left
      apply card_le_card
      intro x hx
      rcases mem_insert.mp (rs'' hx) with rfl | h'
      · exact (hi (mem_sdiff.mp hx).1).elim
      exact h'
  omega

theorem two_mark_bound (h : Hyp X B M i k H) (hm : M.card = 2) :
    H.image (fun R => R ∩ outside X M i) ⊆ layers₂ (outside X M i) k := by
  apply image_subset_iff.mpr
  intro R hR
  obtain ⟨h₁,h₂⟩ := projection_bounds h hR
  simp only [layers₂, mem_union, mem_powersetCard, inter_subset_right, true_and]
  omega

theorem three_mark_bound (h : Hyp X B M i k H) (hm : M.card = 3) :
    H.image (fun R => R ∩ outside X M i) ⊆ layers₃ (outside X M i) k := by
  apply image_subset_iff.mpr
  intro R hR
  obtain ⟨h₁,h₂⟩ := projection_bounds h hR
  simp only [layers₃, layers₂, mem_union, mem_powersetCard, inter_subset_right, true_and]
  omega

theorem three_mark_strict (hk : 4 ≤ k) (h : Hyp X B M i k H) (hm : M.card = 3) :
    H.card < (2*k-2).choose k := by
  have hi := projection_injective h (by omega)
  have bound := (card_le_card (three_mark_bound h hm)).trans (card_layers₃ _ _)
  rw [card_image_iff.mpr hi, card_outside h, hm,
    show 2*k-1-(3+1) = 2*k-5 by omega] at bound
  have pos := Nat.choose_pos (n := 2*k-5) (k := k-2) (by omega)
  have eq := three_layer_identity hk
  omega

/-- If a projected edge consists solely of k-2 units,
both marked columns have to be selected. -/
private theorem first_witness (h : Hyp X B M i k H)
    (hm : M.card = 2) {L R : Finset α} (hl : L.card = k-2) (hk : 4 ≤ k)
    (ld : Disjoint L B) (hr : R ∈ H) (er : R ∩ outside X M i = L) :
    R ∩ B = M := by
  have rb : R ∩ B ⊆ M := by
    intro x hx
    obtain ⟨xr,xb⟩ := mem_inter.mp hx
    by_contra xn
    have xi : x ≠ i := fun eq => h.absent (eq ▸ xb)
    have xd : x ∈ outside X M i :=
      mem_sdiff.mpr ⟨h.inside R hr xr, by simp [xi,xn]⟩
    have xl : x ∈ L := er ▸ mem_inter.mpr ⟨xr, xd⟩
    exact disjoint_left.mp ld xl xb
  apply eq_of_subset_of_card_le rb
  have sub : R ⊆ insert i (L ∪ (R ∩ B)) := by
    intro x hx
    by_cases xi : x = i
    · exact mem_insert.mpr (Or.inl xi)
    refine mem_insert.mpr <| Or.inr <| mem_union.mpr ?_
    by_cases xb : x ∈ B
    · exact Or.inr (mem_inter.mpr ⟨hx,xb⟩)
    have xm : x ∉ M := fun xm => xb (h.marks xm)
    have xd : x ∈ outside X M i :=
      mem_sdiff.mpr ⟨h.inside R hr hx, by simp [xi,xm]⟩
    exact Or.inl (er ▸ mem_inter.mpr ⟨hx,xd⟩)
  have bound := (card_le_card sub).trans (card_insert_le i _)
  have un := card_union_le L (R ∩ B)
  have rcard := h.uniform R hr
  have ns := h.nonsingleton R hr
  omega

/-- Add a visible nonunit to the first witness. Exactly one marked
column must now be chosen. -/
private theorem second_witness (h : Hyp X B M i k H)
    {L S : Finset α} {z : α} (hl : L.card = k-2) (hk : 4 ≤ k)
    (ld : Disjoint L B) (hz : z ∈ B) (zn : z ∉ M)
    (hs : S ∈ H) (es : S ∩ outside X M i = insert z L) :
    (S ∩ M).card = 1 := by
  have sub : insert z L ⊆ S := es ▸ inter_subset_left
  have zsb : z ∈ S ∩ B := mem_inter.mpr ⟨sub (mem_insert_self z L),hz⟩
  have sc : S ∩ B ⊆ insert z (S ∩ M) := by
    intro x hx
    obtain ⟨xs,xb⟩ := mem_inter.mp hx
    by_cases xm : x ∈ M
    · exact mem_insert.mpr <| Or.inr (mem_inter.mpr ⟨xs,xm⟩)
    have xi : x ≠ i := fun eq => h.absent (eq ▸ xb)
    have xd : x ∈ outside X M i :=
      mem_sdiff.mpr ⟨h.inside S hs xs, by simp [xi,xm]⟩
    have xl : x ∈ insert z L := es ▸ mem_inter.mpr ⟨xs,xd⟩
    rcases mem_insert.mp xl with eq | xL
    · exact mem_insert.mpr (Or.inl eq)
    exact (disjoint_left.mp ld xL xb).elim
  have lo := (card_le_card sc).trans (card_insert_le z _)
  have ns := h.nonsingleton S hs
  have pos := card_pos.mpr (show (S ∩ B).Nonempty from ⟨z,zsb⟩)
  have un : insert z L ∪ (S ∩ M) ⊆ S := union_subset sub inter_subset_left
  have disj : Disjoint (insert z L) (S ∩ M) := by
    rw [disjoint_left]
    intro x hx hx'
    have xm := (mem_inter.mp hx').2
    rcases mem_insert.mp hx with eq | xl
    · exact zn (eq ▸ xm)
    exact disjoint_left.mp ld xl (h.marks xm)
  have hi := card_le_card un
  have zl : z ∉ L := fun zl => disjoint_left.mp ld zl hz
  rw [card_union_of_disjoint disj, card_insert_of_not_mem zl, h.uniform S hs] at hi
  omega

theorem witness_exclusion (h : Hyp X B M i k H) (hk : 4 ≤ k) (hm : M.card = 2)
    {L : Finset α} {z : α} (hl : L.card = k-2) (ld : Disjoint L B)
    (hz : z ∈ B) (zn : z ∉ M) :
    ¬ (L ∈ H.image (fun R => R ∩ outside X M i) ∧
      insert z L ∈ H.image (fun R => R ∩ outside X M i)) := by
  rintro ⟨hL,hL'⟩
  obtain ⟨R,hr,er⟩ := mem_image.mp hL
  obtain ⟨S,hs,es⟩ := mem_image.mp hL'
  have rm := first_witness h hm hl hk ld hr er
  have sm := second_witness h hl hk ld hz zn hs es
  have eq : (R ∩ B) \ (S ∩ B) = M \ (S ∩ M) := by
    rw [rm]
    ext x
    simp only [mem_sdiff,mem_inter]
    exact ⟨fun ⟨xm,hn⟩ => ⟨xm, fun hx => hn ⟨hx.1,h.marks xm⟩⟩,
      fun ⟨xm,hn⟩ => ⟨xm,fun hx => hn ⟨hx.1,xm⟩⟩⟩
  have dir := h.directional R hr S hs (by rw [eq]; exact sdiff_subset)
  rw [eq, card_sdiff inter_subset_right, hm, sm] at dir
  exact dir rfl

theorem two_mark_strict (hk : 4 ≤ k) (h : Hyp X B M i k H) (hm : M.card = 2)
    (hb : 3 ≤ B.card) (hb' : B.card ≤ 4) :
    H.card < (2*k-2).choose k := by
  have sub : insert i B ⊆ X := by
    intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · exact h.anchor
    exact h.nonunits hx
  have units : k-2 ≤ (X \ insert i B).card := by
    rw [card_sdiff sub, card_insert_of_not_mem h.absent, h.ground]
    omega
  obtain ⟨L,hl,cl⟩ := exists_subset_card_eq units
  obtain ⟨z,hz,zn⟩ := exists_mem_not_mem_of_card_lt_card
    (show M.card < B.card by omega)
  have ld : Disjoint L B := by
    rw [disjoint_left]
    exact fun _ hx xb => (mem_sdiff.mp (hl hx)).2 (mem_insert.mpr (Or.inr xb))
  have subL : L ⊆ outside X M i := by
    intro x hx
    obtain ⟨xx,xb⟩ := mem_sdiff.mp (hl hx)
    refine mem_sdiff.mpr ⟨xx,fun xm => xb ?_⟩
    rcases mem_insert.mp xm with xi | xm
    · exact mem_insert.mpr (Or.inl xi)
    exact mem_insert.mpr (Or.inr (h.marks xm))
  have zi : z ≠ i := fun eq => h.absent (eq ▸ hz)
  have subZ : insert z L ⊆ outside X M i := by
    intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · exact mem_sdiff.mpr ⟨h.nonunits hz,by simp [zi,zn]⟩
    exact subL hx
  have zL : z ∉ L := fun zl => disjoint_left.mp ld zl hz
  have strict : H.image (fun R => R ∩ outside X M i) ⊂ layers₂ (outside X M i) k := by
    refine Finset.ssubset_iff_subset_ne.mpr ⟨two_mark_bound h hm, fun eq => ?_⟩
    apply witness_exclusion h hk hm cl ld hz zn
    rw [eq]
    have cl' : (insert z L).card = k-1 := by
      rw [card_insert_of_not_mem zL, cl]
      omega
    simp only [layers₂, mem_union, mem_powersetCard, subL, subZ, cl, cl']
    simp
  have bound := lt_of_lt_of_le (card_lt_card strict) (card_layers₂ _ _)
  rw [card_image_iff.mpr (projection_injective h (by omega)), card_outside h, hm,
    show 2*k-1-(2+1) = 2*k-4 by omega, two_layer_identity hk] at bound
  exact bound

/-- Manuscript36, section 3.5, the entire strict branch.
Here B consists of all nonunit columns, M of all negative columns.
The hypothesis b ≤ 2|M| encapsulates the disjoint-support argument. -/
theorem marks_strict (hk : 4 ≤ k) (h : Hyp X B M i k H)
    (hb : 3 ≤ B.card) (neg : B.card ≤ 2 * M.card) :
    H.card < (2*k-2).choose k := by
  by_cases three : 3 ≤ M.card
  · obtain ⟨N,sub,hn⟩ := exists_subset_card_eq three
    have h' : Hyp X B N i k H := {
      ground := h.ground
      anchor := h.anchor
      absent := h.absent
      nonunits := h.nonunits
      marks := sub.trans h.marks
      inside := h.inside
      uniform := h.uniform
      nonsingleton := h.nonsingleton
      directional := fun R hr S hs w => h.directional R hr S hs (w.trans sub) }
    exact three_mark_strict hk h' hn
  exact two_mark_strict hk h (by omega) hb (by omega)

end Marks36

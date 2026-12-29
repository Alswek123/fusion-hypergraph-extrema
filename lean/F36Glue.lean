import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/-!
Gluing the two deletion models for an arbitrary uniform family.
A vertex in model A must be avoided. In model B two distinct vertices
have the same membership status. No structure on the family is required
outside the k-subsets of the stated ground set.
-/

namespace F36Glue

open Finset

variable {X : Type*} [DecidableEq X] {D : Finset X} {H : Finset X → Prop}
  {k : ℕ} {x y z w p q : X}

/-- Model A on a finite ground set. -/
def IsA (D : Finset X) (H : Finset X → Prop) (k : ℕ) (p : X) : Prop :=
  p ∈ D ∧ ∀ S ⊆ D, S.card = k → (H S ↔ p ∉ S)

/-- Model B on a finite ground set. -/
def IsB (D : Finset X) (H : Finset X → Prop) (k : ℕ) (y z : X) : Prop :=
  y ∈ D ∧ z ∈ D ∧ y ≠ z ∧
    ∀ S ⊆ D, S.card = k → (H S ↔ (y ∈ S ↔ z ∈ S))

def Model (D : Finset X) (H : Finset X → Prop) (k : ℕ) : Prop :=
  (∃ p, IsA D H k p) ∨ (∃ y z, IsB D H k y z)

/-- Deletion is literal restriction, so the same predicate occurs everywhere. -/
def LocalModels (D : Finset X) (H : Finset X → Prop) (k : ℕ) : Prop :=
  ∀ x ∈ D, Model (D.erase x) H k

private lemma erase_bound (D : Finset X) (x : X) :
    D.card ≤ (D.erase x).card + 1 := by
  by_cases hx : x ∈ D
  · rw [card_erase_of_mem hx]
    omega
  · rw [erase_eq_of_not_mem hx]
    omega

private lemma three_card (x y z : X) : ({x,y,z} : Finset X).card ≤ 3 := by
  have h₁ := card_insert_le x ({y,z} : Finset X)
  have h₂ := card_insert_le y ({z} : Finset X)
  have h₃ := card_singleton z
  omega

omit [DecidableEq X] in
private lemma outside (S : Finset X) (h : S.card < D.card) :
    ∃ x ∈ D, x ∉ S := by
  by_contra h'
  apply (not_le_of_gt h)
  apply card_le_card
  intro x hx
  by_contra hx'
  exact h' ⟨x, hx, hx'⟩

/-- Three prescribed points may coincide. The forbidden point may be absent. -/
private lemma witness (hk : 3 ≤ k) (hd : k+1 ≤ D.card) {a b c u : X}
    (ha : a ∈ D) (hb : b ∈ D) (hc : c ∈ D)
    (hau : a ≠ u) (hbu : b ≠ u) (hcu : c ≠ u) :
    ∃ S ⊆ D, S.card = k ∧ a ∈ S ∧ b ∈ S ∧ c ∈ S ∧ u ∉ S := by
  have he := erase_bound D u
  have ht : ({a,b,c} : Finset X) ⊆ D.erase u := by
    simp [insert_subset_iff, ha, hb, hc, hau, hbu, hcu]
  obtain ⟨S, hsub, hD, hcard⟩ :=
    exists_subsuperset_card_eq ht ((three_card a b c).trans hk) (by omega)
  obtain ⟨ha', hb', hc'⟩ : a ∈ S ∧ b ∈ S ∧ c ∈ S := by
    simpa [insert_subset_iff] using hsub
  obtain ⟨hS, hu⟩ := subset_erase.mp hD
  exact ⟨S, hS, hcard, ha', hb', hc', hu⟩

omit [DecidableEq X] in
lemma IsB.symm (h : IsB D H k y z) : IsB D H k z y := by
  refine ⟨h.2.1, h.1, h.2.2.1.symm, ?_⟩
  intro S hS hs
  exact (h.2.2.2 S hS hs).trans iff_comm

lemma IsB.erase (h : IsB D H k y z) (hy : y ≠ w) (hz : z ≠ w) :
    IsB (D.erase w) H k y z := by
  refine ⟨mem_erase.mpr ⟨hy,h.1⟩, mem_erase.mpr ⟨hz,h.2.1⟩, h.2.2.1, ?_⟩
  intro S hS hs
  exact h.2.2.2 S (subset_erase.mp hS).1 hs

/-- An implication on all edges of model B detects an endpoint of its pair.
The forced point q need not be in the ground set a priori. -/
lemma IsB.detect (h : IsB D H k y z) (hk : 3 ≤ k) (hd : k+1 ≤ D.card)
    (hp : p ∈ D) (hpq : p ≠ q)
    (hforce : ∀ S ⊆ D, S.card = k → H S → p ∈ S → q ∈ S) :
    q = y ∨ q = z := by
  by_cases hy : y = q
  · exact Or.inl hy.symm
  by_cases hz : z = q
  · exact Or.inr hz.symm
  obtain ⟨S,hS,hs,hy',hz',hp',hq'⟩ := witness hk hd h.1 h.2.1 hp hy hz hpq
  have hHS := (h.2.2.2 S hS hs).mpr (iff_of_true hy' hz')
  exact False.elim (hq' (hforce S hS hs hHS hp'))

omit [DecidableEq X] in
private lemma pair_order (h : p ≠ q) (hp : p = y ∨ p = z)
    (hq : q = y ∨ q = z) : (p = y ∧ q = z) ∨ (p = z ∧ q = y) := by
  rcases hp with rfl | rfl <;> rcases hq with hq | hq
  · exact False.elim (h hq.symm)
  · exact Or.inl ⟨rfl, hq⟩
  · exact Or.inr ⟨rfl, hq⟩
  · exact False.elim (h hq.symm)

/-- Uniqueness of the pair already on k+1 or more points. -/
theorem IsB.unique (h : IsB D H k y z) (hk : 3 ≤ k) (hd : k+1 ≤ D.card)
    (g : IsB D H k p q) : (p = y ∧ q = z) ∨ (p = z ∧ q = y) := by
  apply pair_order g.2.2.1
  · apply h.detect hk hd g.2.1 g.2.2.1.symm
    intro S hS hs e
    exact ((g.2.2.2 S hS hs).mp e).mpr
  · apply h.detect hk hd g.1 g.2.2.1
    intro S hS hs e
    exact ((g.2.2.2 S hS hs).mp e).mp

/-- A B-family on the overlap rules out a model A one-point extension. -/
lemma IsB.not_extend_A (h : IsB (D.erase x) H k y z)
    (hk : 3 ≤ k) (hd : k+1 ≤ (D.erase x).card) (a : IsA D H k p) : False := by
  by_cases hpx : p = x
  · subst p
    obtain ⟨S,hS,hs,hy,_,_,hz⟩ :=
      witness hk hd h.1 h.1 h.1 h.2.2.1 h.2.2.1 h.2.2.1
    have e := (a.2 S (subset_erase.mp hS).1 hs).mpr (subset_erase.mp hS).2
    exact hz (((h.2.2.2 S hS hs).mp e).mp hy)
  · obtain ⟨S,hS,hs,hy,hz,hp,_⟩ :=
      witness hk hd h.1 h.2.1 (mem_erase.mpr ⟨hpx,a.1⟩)
        (mem_erase.mp h.1).1 (mem_erase.mp h.2.1).1 hpx
    have e := (h.2.2.2 S hS hs).mpr (iff_of_true hy hz)
    exact ((a.2 S (subset_erase.mp hS).1 hs).mp e) hp

/-- If a B-family on a deletion extends to a B-family, neither endpoint
of the extended pair could have been deleted. -/
private lemma avoids_deleted (h : IsB (D.erase x) H k y z)
    (hk : 3 ≤ k) (hd : k+1 ≤ (D.erase x).card) (g : IsB D H k p q) :
    p ≠ x := by
  intro hp
  subst p
  have hq : q ∈ D.erase x := mem_erase.mpr ⟨g.2.2.1.symm,g.2.1⟩
  have hf : x = y ∨ x = z := by
    apply h.detect hk hd hq g.2.2.1.symm
    intro S hS hs e
    exact ((g.2.2.2 S (subset_erase.mp hS).1 hs).mp e).mpr
  rcases hf with hy | hz
  · exact (mem_erase.mp h.1).1 hy.symm
  · exact (mem_erase.mp h.2.1).1 hz.symm

/-- Any extension that is one of the two models preserves a detectable pair. -/
theorem IsB.extend (h : IsB (D.erase x) H k y z)
    (hk : 3 ≤ k) (hd : k+1 ≤ (D.erase x).card) (g : Model D H k) :
    IsB D H k y z := by
  rcases g with ⟨p, a⟩ | ⟨p,q,b⟩
  · exact False.elim (h.not_extend_A hk hd a)
  · have bp := b.erase (avoids_deleted h hk hd b) (avoids_deleted h hk hd b.symm)
    rcases h.unique hk hd bp with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact b
    · exact b.symm

private lemma double_card (hd : k+3 ≤ D.card) (x w : X) :
    k+1 ≤ ((D.erase x).erase w).card := by
  have hx := erase_bound D x
  have hw := erase_bound (D.erase x) w
  omega

private lemma commute (D : Finset X) (x w : X) :
    (D.erase x).erase w = (D.erase w).erase x := by
  ext v
  simp only [mem_erase]
  exact ⟨fun h => ⟨h.2.1,h.1,h.2.2⟩, fun h => ⟨h.2.1,h.1,h.2.2⟩⟩

/-- Two deletions of type A have the same isolate when the first isolate
survives the second deletion. -/
lemma IsA.agree (a : IsA (D.erase x) H k y) (b : IsA (D.erase w) H k z)
    (hk : 3 ≤ k) (hd : k+3 ≤ D.card) (hy : y ≠ w) : y = z := by
  by_contra hyz
  have hm : y ∈ (D.erase x).erase w := mem_erase.mpr ⟨hy,a.1⟩
  obtain ⟨S,hS,hs,hys,_,_,hzs⟩ :=
    witness hk (double_card hd x w) hm hm hm hyz hyz hyz
  have hx := (subset_erase.mp hS).1
  rw [commute] at hS
  have hw := (subset_erase.mp hS).1
  exact ((a.2 S hx hs).mp ((b.2 S hw hs).mpr hzs)) hys

/-- A-only deletions are impossible. Use three deletions, with the third
chosen to leave the first two isolates on their respective overlaps. -/
theorem not_all_A (hk : 3 ≤ k) (hd : k+3 ≤ D.card)
    (h : ∀ x ∈ D, ∃ y, IsA (D.erase x) H k y) : False := by
  obtain ⟨x,hx⟩ := card_pos.mp (show 0 < D.card by omega)
  obtain ⟨y,a⟩ := h x hx
  obtain ⟨z,b⟩ := h y (mem_erase.mp a.1).2
  have ht := three_card x y z
  obtain ⟨w,hw,hw'⟩ := outside ({x,y,z} : Finset X) (show _ < D.card by omega)
  obtain ⟨p,c⟩ := h w hw
  have hyw : y ≠ w := fun h' => hw' (by rw [← h']; simp)
  have hzw : z ≠ w := fun h' => hw' (by rw [← h']; simp)
  have hyp := a.agree c hk hd hyw
  have hzp := b.agree c hk hd hzw
  exact (mem_erase.mp b.1).1 (hzp.trans hyp.symm)

theorem LocalModels.has_B (h : LocalModels D H k) (hk : 3 ≤ k)
    (hd : k+3 ≤ D.card) :
    ∃ x ∈ D, ∃ y z, IsB (D.erase x) H k y z := by
  by_contra hn
  apply not_all_A (H := H) hk hd
  intro x hx
  rcases h x hx with a | b
  · exact a
  · exact False.elim (hn ⟨x,hx,b⟩)

/-- One B-deletion fixes every deletion outside its pair. -/
theorem IsB.propagate (b : IsB (D.erase x) H k y z) (hk : 3 ≤ k)
    (hd : k+3 ≤ D.card) (h : LocalModels D H k)
    (hw : w ∈ D) (hy : y ≠ w) (hz : z ≠ w) :
    IsB (D.erase w) H k y z := by
  have t := b.erase hy hz
  rw [commute] at t
  exact t.extend hk (double_card hd w x) (h w hw)

/-- Every k-set misses a point outside the pair. -/
theorem IsB.global_of_delete (b : IsB (D.erase x) H k y z) (hk : 3 ≤ k)
    (hd : k+3 ≤ D.card) (h : LocalModels D H k) :
    IsB D H k y z := by
  refine ⟨(mem_erase.mp b.1).2, (mem_erase.mp b.2.1).2, b.2.2.1, ?_⟩
  intro S hS hs
  have h₁ := card_insert_le y (insert z S)
  have h₂ := card_insert_le z S
  obtain ⟨w,hw,hw'⟩ := outside (insert y (insert z S)) (show _ < D.card by omega)
  have hyw : y ≠ w := fun h' => hw' (by rw [← h']; simp)
  have hzw : z ≠ w := fun h' => hw' (by rw [← h']; simp)
  have hws : w ∉ S := fun h' => hw' (by simp [h'])
  exact (b.propagate hk hd h hw hyw hzw).2.2.2 S (subset_erase.mpr ⟨hS,hws⟩) hs

/-- The gluing implication holds for all ground sets of size at least k+3. -/
theorem glue (hk : 3 ≤ k) (hd : k+3 ≤ D.card) (h : LocalModels D H k) :
    ∃ y z, IsB D H k y z := by
  obtain ⟨_,_,y,z,b⟩ := h.has_B hk hd
  exact ⟨y,z,b.global_of_delete hk hd h⟩

/-- Deleting a member of the pair leaves type A, with its partner isolated. -/
lemma IsB.erase_first (b : IsB D H k y z) : IsA (D.erase y) H k z := by
  refine ⟨mem_erase.mpr ⟨b.2.2.1.symm,b.2.1⟩, ?_⟩
  intro S hS hs
  obtain ⟨hsD, hy⟩ := subset_erase.mp hS
  rw [b.2.2.2 S hsD hs]
  simp [hy]

theorem IsB.local_models (b : IsB D H k y z) : LocalModels D H k := by
  intro x _
  by_cases hy : y = x
  · subst x
    exact Or.inl ⟨z,b.erase_first⟩
  by_cases hz : z = x
  · subst x
    exact Or.inl ⟨y,b.symm.erase_first⟩
  exact Or.inr ⟨y,z,b.erase hy hz⟩

/-- A converse and uniqueness up to swapping are included. -/
theorem glue_iff_unique (hk : 3 ≤ k) (hd : k+3 ≤ D.card) :
    LocalModels D H k ↔
    ∃ y z, IsB D H k y z ∧ ∀ p q, IsB D H k p q →
      ((p = y ∧ q = z) ∨ (p = z ∧ q = y)) := by
  constructor
  · intro h
    obtain ⟨y,z,b⟩ := glue hk hd h
    exact ⟨y,z,b,fun _ _ => b.unique hk (by omega)⟩
  · rintro ⟨_,_,b,_⟩
    exact b.local_models

/-- Manuscript §4.2, in the original parameter range. -/
theorem glue_2k (hk : 3 ≤ k) (hd : D.card = 2*k)
    (h : ∀ x ∈ D, (∃ p, IsA (D.erase x) H k p) ∨
      (∃ y z, IsB (D.erase x) H k y z)) :
    ∃ y z, IsB D H k y z :=
  glue hk (by omega) h

/-- Same implication on a finite type with all model predicates expanded. -/
theorem glue_univ [Fintype X] (hk : 3 ≤ k) (hd : Fintype.card X = 2*k)
    (h : ∀ x : X,
      (∃ p : X, p ≠ x ∧ ∀ S : Finset X, S.card = k → x ∉ S → (H S ↔ p ∉ S)) ∨
      (∃ y z : X, y ≠ x ∧ z ≠ x ∧ y ≠ z ∧
        ∀ S : Finset X, S.card = k → x ∉ S → (H S ↔ (y ∈ S ↔ z ∈ S)))) :
    ∃ y z : X, y ≠ z ∧ ∀ S : Finset X, S.card = k → (H S ↔ (y ∈ S ↔ z ∈ S)) := by
  have h' : LocalModels univ H k := by
    intro x _
    rcases h x with ⟨p,hp,a⟩ | ⟨y,z,hy,hz,hyz,b⟩
    · exact Or.inl ⟨p,mem_erase.mpr ⟨hp, mem_univ p⟩,
        fun S hS hs => a S hs (subset_erase.mp hS).2⟩
    · exact Or.inr ⟨y,z,mem_erase.mpr ⟨hy,mem_univ y⟩,
        mem_erase.mpr ⟨hz,mem_univ z⟩,hyz,
        fun S hS hs => b S hs (subset_erase.mp hS).2⟩
  obtain ⟨y,z,b⟩ := glue hk (D := univ) (H := H) (by rw [card_univ]; omega) h'
  exact ⟨y,z,b.2.2.1,fun S => b.2.2.2 S (subset_univ S)⟩

end F36Glue

#print axioms F36Glue.IsB.symm
#print axioms F36Glue.IsB.erase
#print axioms F36Glue.IsB.detect
#print axioms F36Glue.IsB.unique
#print axioms F36Glue.IsB.not_extend_A
#print axioms F36Glue.IsB.extend
#print axioms F36Glue.IsA.agree
#print axioms F36Glue.not_all_A
#print axioms F36Glue.LocalModels.has_B
#print axioms F36Glue.IsB.propagate
#print axioms F36Glue.IsB.global_of_delete
#print axioms F36Glue.glue
#print axioms F36Glue.IsB.erase_first
#print axioms F36Glue.IsB.local_models
#print axioms F36Glue.glue_iff_unique
#print axioms F36Glue.glue_2k
#print axioms F36Glue.glue_univ

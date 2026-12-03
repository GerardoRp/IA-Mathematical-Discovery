/-
Auditoría C7 (problema 8a de Anderson) — archivo NUEVO de Claude; no modifica el proyecto.
Proyecto: frenzymath/Anderson-Conjecture @ b8bd37b72ced46bb2d52fef583b8656a29019d3c
(Lean v4.29.0-rc8, Mathlib v4.29.0-rc8 = 698d2b68).
Sustituto parcial de Comparator (que requiere landrun, solo Linux): se copian literalmente las
definiciones y el enunciado de Challenge.lean en un espacio de nombres aparte y se comprueba con el
núcleo que `main_theorem` (del proyecto `Anderson`) es una prueba de ese enunciado.
-/
import Anderson

namespace Chal

variable (R : Type*) [CommRing R] [IsLocalRing R]

/-- Copia literal de Challenge.lean. -/
def IsQuasiComplete : Prop :=
  ∀ (A : ℕ → Ideal R), Antitone A →
    ∀ (k : ℕ), ∃ s, A s ≤ (⨅ n, A n) ⊔ (IsLocalRing.maximalIdeal R) ^ k

/-- Copia literal de Challenge.lean. -/
def IsWeaklyQuasiComplete : Prop :=
  ∀ (A : ℕ → Ideal R), Antitone A → (⨅ n, A n) = ⊥ →
    ∀ (k : ℕ), ∃ s, A s ≤ (IsLocalRing.maximalIdeal R) ^ k

end Chal

/-- Enunciado de Challenge.lean (con las definiciones copiadas), cerrado por `main_theorem`. -/
theorem challenge_statement_check :
    ∃ (R : Type) (_ : CommRing R) (_ : IsLocalRing R) (_ : IsNoetherianRing R),
      Chal.IsWeaklyQuasiComplete R ∧ ¬ Chal.IsQuasiComplete R :=
  main_theorem

#print axioms main_theorem
#print axioms challenge_statement_check
#check @main_theorem
#print IsQuasiComplete
#print IsWeaklyQuasiComplete

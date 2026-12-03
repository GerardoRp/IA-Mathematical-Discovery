/-
Auditoría C3 (Erdős #1051) — archivo NUEVO de Claude; no modifica la prueba original.
Proyecto: plby/lean-proofs @ 8822f7dd, src/v4.29.1 (Lean v4.29.1, Mathlib v4.29.1 = 5e932f97).
-/
import ErdosProblems.Erdos1051

-- 1. Axiomas
#print axioms Erdos1051.erdos_1051_irrational
#check @Erdos1051.erdos_1051_irrational

-- 2. Alcance: en Mathlib el `liminf` real de una sucesión no acotada superiormente vale 0
--    (valor por defecto de `sSup` en ℝ). Por eso la hipótesis `1 < liminf (a n)^(1/2^n)`
--    del teorema formal NO cubre el caso liminf = ∞, que sí cubre el enunciado de
--    Formal Conjectures (que toma el liminf en `EReal`).
theorem liminf_real_unbounded_eq_zero :
    Filter.atTop.liminf (fun n : ℕ => (n : ℝ)) = 0 := by
  rw [Filter.liminf_eq]
  apply Real.sSup_of_not_bddAbove
  rintro ⟨B, hB⟩
  have hmem : B + 1 ∈ {a : ℝ | ∀ᶠ n : ℕ in Filter.atTop, a ≤ (n : ℝ)} := by
    simp only [Set.mem_setOf_eq]
    filter_upwards [Filter.eventually_ge_atTop ⌈B + 1⌉₊] with n hn
    exact le_trans (Nat.le_ceil _) (by exact_mod_cast hn)
  linarith [hB hmem]

-- 3. Ejemplo concreto: a n = 2^(2^n·(n+1)) es estrictamente creciente, a_n^(1/2^n) = 2^(n+1) → ∞,
--    luego cumple la condición de Erdős (liminf = ∞ > 1), pero no la hipótesis del teorema formal.
theorem ejemplo_fuera_de_alcance :
    ¬ (1 < Filter.atTop.liminf
        (fun n : ℕ => ((2 ^ (2 ^ n * (n + 1)) : ℕ) : ℝ) ^ ((1 : ℝ) / 2 ^ n))) := by
  have key : ∀ n : ℕ, ((2 ^ (2 ^ n * (n + 1)) : ℕ) : ℝ) ^ ((1 : ℝ) / 2 ^ n) = 2 ^ (n + 1) := by
    intro n
    have h2 : (0 : ℝ) ≤ 2 := by norm_num
    push_cast
    rw [← Real.rpow_natCast (2 : ℝ) (2 ^ n * (n + 1)), ← Real.rpow_mul h2]
    have : ((2 ^ n * (n + 1) : ℕ) : ℝ) * (1 / 2 ^ n) = (n + 1 : ℕ) := by
      push_cast; field_simp
    rw [this, Real.rpow_natCast]
  simp_rw [key]
  have hz : Filter.atTop.liminf (fun n : ℕ => (2 : ℝ) ^ (n + 1)) = 0 := by
    rw [Filter.liminf_eq]
    apply Real.sSup_of_not_bddAbove
    rintro ⟨B, hB⟩
    have hmem : B + 1 ∈ {a : ℝ | ∀ᶠ n in Filter.atTop, a ≤ (2 : ℝ) ^ (n + 1)} := by
      simp only [Set.mem_setOf_eq]
      filter_upwards [Filter.eventually_ge_atTop ⌈B + 1⌉₊] with n hn
      calc B + 1 ≤ (⌈B + 1⌉₊ : ℝ) := Nat.le_ceil _
        _ ≤ n := by exact_mod_cast hn
        _ ≤ 2 ^ n := by exact_mod_cast (Nat.lt_two_pow_self).le
        _ ≤ 2 ^ (n + 1) := pow_le_pow_right₀ (by norm_num) (Nat.le_succ n)
    linarith [hB hmem]
  rw [hz]; norm_num

#print axioms liminf_real_unbounded_eq_zero
#print axioms ejemplo_fuera_de_alcance

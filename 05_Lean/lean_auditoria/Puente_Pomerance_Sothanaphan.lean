/-
Puente formal C6 (archivo NUEVO de Claude, cierre X4.1). No modifica ninguna prueba original.

Objetivo: comprobar en Lean la implicación descrita en el anexo C / Informe X4:
  Pomerance (2026), teorema 2 (en la versión formalizada `Erdos728p.theorem_1_2`, con la
  constante 0.5 en lugar de 0.8)  ⟹  Sothanaphan (2026), teorema 1 (ventana logarítmica
  bilateral, cotas proporcionales εn ≤ a,b ≤ (1−ε)n, infinitas ternas).

La prueba usa únicamente `Erdos728p.theorem_1_2` (no importa `Erdos728b`, la prueba de Aristotle),
de modo que verifica que la ruta "Pomerance ⇒ #728" es independiente de la prueba de la IA.
Entorno: plby/lean-proofs @ 8822f7dd, src/v4.24.0 (Lean v4.24.0, Mathlib f897ebcf).
-/
import ErdosProblems.Erdos728p

open Real Filter
open scoped Nat

namespace PuenteC6

/-- Ternas del teorema 1 de Sothanaphan (2026) para constantes `C₁ < C₂` y `ε`. -/
def SothanaphanTriples (C₁ C₂ ε : ℝ) : Set (ℕ × ℕ × ℕ) :=
  {t | ε * (t.2.2 : ℝ) ≤ t.1 ∧ (t.1 : ℝ) ≤ (1 - ε) * t.2.2 ∧
       ε * (t.2.2 : ℝ) ≤ t.2.1 ∧ (t.2.1 : ℝ) ≤ (1 - ε) * t.2.2 ∧
       t.1 ! * t.2.1 ! ∣ t.2.2 ! * (t.1 + t.2.1 - t.2.2)! ∧
       C₁ * Real.log t.2.2 < ((t.1 + t.2.1 - t.2.2 : ℕ) : ℝ) ∧
       ((t.1 + t.2.1 - t.2.2 : ℕ) : ℝ) < C₂ * Real.log t.2.2}

/-- Paso 1. De la densidad nula del conjunto malo (`theorem_1_2`) se obtienen `m` buenos
arbitrariamente grandes. -/
lemma good_m_unbounded (N : ℕ) :
    ∃ m ≥ N, 1 ≤ m ∧
      ∀ k ∈ Finset.Icc 1 (Erdos728p.K_small m), (m + k).choose k ∣ (2 * m).choose m := by
  by_contra hcon
  push_neg at hcon
  have hb := Erdos728p.theorem_1_2.bound (show (0:ℝ) < 1 / 2 by norm_num)
  rw [Filter.eventually_atTop] at hb
  obtain ⟨X0, hX0⟩ := hb
  set M : ℕ := max (⌈X0⌉₊) (4 * (N + 1)) with hM
  have hMX : X0 ≤ (M : ℝ) :=
    le_trans (Nat.le_ceil X0) (by exact_mod_cast le_max_left _ _)
  have h := hX0 (M : ℝ) hMX
  have h' : ((Erdos728p.bad_set_intrinsic_1_2 (M : ℝ)).card : ℝ) ≤ 1 / 2 * (M : ℝ) := by
    simpa [Real.norm_eq_abs] using h
  have hsub : Finset.Icc (N + 1) M ⊆ Erdos728p.bad_set_intrinsic_1_2 (M : ℝ) := by
    intro m hm
    rw [Finset.mem_Icc] at hm
    unfold Erdos728p.bad_set_intrinsic_1_2
    rw [Finset.mem_filter, Finset.mem_Icc, Nat.floor_natCast]
    exact ⟨⟨by omega, hm.2⟩, hcon m (by omega) (by omega)⟩
  have hcard := Finset.card_le_card hsub
  rw [Nat.card_Icc] at hcard
  have hM4 : 4 * (N + 1) ≤ M := le_max_right _ _
  have h1 : ((M + 1 - (N + 1) : ℕ) : ℝ) ≤
      ((Erdos728p.bad_set_intrinsic_1_2 (M : ℝ)).card : ℝ) := by exact_mod_cast hcard
  have h2 : ((M + 1 - (N + 1) : ℕ) : ℝ) = (M : ℝ) - N := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  have hMN : (4 : ℝ) * (N + 1) ≤ M := by exact_mod_cast hM4
  linarith

/-- Paso 2. `C(m+k,k) ∣ C(2m,m)` implica `(m+k)! m! ∣ (2m)! k!`. -/
lemma fact_dvd_of_choose_dvd (m k : ℕ) (h : (m + k).choose k ∣ (2 * m).choose m) :
    (m + k)! * m ! ∣ (2 * m)! * k ! := by
  obtain ⟨q, hq⟩ := h
  have e1 : (2 * m).choose m * m ! * m ! = (2 * m)! := by
    have := Nat.choose_mul_factorial_mul_factorial (show m ≤ 2 * m by omega)
    rwa [show 2 * m - m = m by omega] at this
  have e2 : (m + k).choose k * k ! * m ! = (m + k)! := by
    have := Nat.choose_mul_factorial_mul_factorial (show k ≤ m + k by omega)
    rwa [show m + k - k = m by omega] at this
  refine ⟨q, ?_⟩
  rw [← e1, ← e2, hq]
  ring

set_option maxHeartbeats 1000000 in
/-- Teorema 1 de Sothanaphan (2026), deducido de la versión formalizada del teorema 2 de
Pomerance (2026). -/
theorem sothanaphan_thm1_of_pomerance (C₁ C₂ ε : ℝ) (hC₁ : 0 < C₁) (hC : C₁ < C₂)
    (hε : 0 < ε) (hε2 : ε < 1 / 2) : (SothanaphanTriples C₁ C₂ ε).Infinite := by
  set c := (C₁ + C₂) / 2 with hc
  have hc1 : C₁ < c := by rw [hc]; linarith
  have hc2 : c < C₂ := by rw [hc]; linarith
  have hcpos : 0 < c := by linarith
  have h12e : 0 < 1 - 2 * ε := by linarith
  set T : ℝ := max (max 1 (768 * c)) (max (-2 * Real.log (1 - 2 * ε)) (1 / (c - C₁) + 1))
    with hT
  have hT1 : 1 ≤ T := le_trans (le_max_left _ _) (le_max_left _ _)
  have hT2 : 768 * c ≤ T := le_trans (le_max_right _ _) (le_max_left _ _)
  have hT3 : -2 * Real.log (1 - 2 * ε) ≤ T := le_trans (le_max_left _ _) (le_max_right _ _)
  have hT4 : 1 / (c - C₁) + 1 ≤ T := le_trans (le_max_right _ _) (le_max_right _ _)
  intro hfin
  obtain ⟨B, hB⟩ := (hfin.image (fun t : ℕ × ℕ × ℕ => t.2.2)).bddAbove
  obtain ⟨m, hmN, hm1, hgood⟩ := good_m_unbounded (max (⌈Real.exp T⌉₊) (B + 1))
  have hmB : B + 1 ≤ m := le_trans (le_max_right _ _) hmN
  have hmexp : Real.exp T ≤ m :=
    le_trans (Nat.le_ceil _) (by exact_mod_cast le_trans (le_max_left _ _) hmN)
  have hmpos : (0 : ℝ) < m := by exact_mod_cast hm1
  -- L = log m ≥ T, t = √L
  set L := Real.log m with hL
  have hLT : T ≤ L := by
    rw [hL, Real.le_log_iff_exp_le hmpos]; exact hmexp
  have hL1 : 1 ≤ L := le_trans hT1 hLT
  set t := Real.sqrt L with ht
  have htt : t ^ 2 = L := Real.sq_sqrt (by linarith)
  have ht0 : 0 ≤ t := Real.sqrt_nonneg L
  have ht1 : 1 ≤ t := by
    rw [ht]; exact Real.one_le_sqrt.mpr hL1
  have htL : t ≤ L := by nlinarith
  -- n = 2m
  have hlogn : Real.log ((2 * m : ℕ) : ℝ) = Real.log 2 + L := by
    push_cast; rw [Real.log_mul (by norm_num) (ne_of_gt hmpos)]
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hlog2' : Real.log 2 < 1 := by have := Real.log_two_lt_d9; linarith
  -- k = ⌊c log n⌋
  set k : ℕ := ⌊c * Real.log ((2 * m : ℕ) : ℝ)⌋₊ with hk
  have hk_le : (k : ℝ) ≤ c * (Real.log 2 + L) := by
    rw [← hlogn]; exact Nat.floor_le (by rw [hlogn]; positivity)
  have hk_gt : c * (Real.log 2 + L) - 1 < k := by
    have := Nat.lt_floor_add_one (c * Real.log ((2 * m : ℕ) : ℝ))
    rw [← hk, hlogn] at this; linarith
  clear_value k
  have hcC : 1 < (c - C₁) * L := by
    have hpos : 0 < c - C₁ := by linarith
    have : 1 / (c - C₁) < L := by linarith
    rw [div_lt_iff₀ hpos] at this; linarith
  have hlow : C₁ * (Real.log 2 + L) < k := by nlinarith
  have hupp : (k : ℝ) < C₂ * (Real.log 2 + L) := by nlinarith
  -- k ≤ K_small m
  have hexp4 : (0.5 * t) ^ 4 / 24 ≤ Real.exp (0.5 * t) := by
    have := Real.pow_div_factorial_le_exp (x := 0.5 * t) (by positivity) 4
    simpa [Nat.factorial] using this
  have hL2 : (0.5 * t) ^ 4 / 24 = L ^ 2 / 384 := by rw [← htt]; ring
  have hcl : c * (Real.log 2 + L) ≤ Real.exp (0.5 * t) := by
    have : c * (Real.log 2 + L) ≤ L ^ 2 / 384 := by nlinarith
    linarith
  have hkK : k ≤ Erdos728p.K_small (m : ℝ) := by
    unfold Erdos728p.K_small
    apply Nat.le_floor
    show (k : ℝ) ≤ Real.exp (0.5 * Real.sqrt (Real.log m))
    rw [← hL, ← ht]; exact hk_le.trans hcl
  have hk1 : 1 ≤ k := by
    have : (0 : ℝ) < k := by nlinarith
    exact_mod_cast this
  have hdiv := hgood k (Finset.mem_Icc.mpr ⟨hk1, hkK⟩)
  -- k ≤ (1 − 2ε) m
  have hkm : (k : ℝ) ≤ (1 - 2 * ε) * m := by
    have h1 : Real.exp (0.5 * t) ≤ (1 - 2 * ε) * m := by
      have hmL : (m : ℝ) = Real.exp L := by rw [hL]; exact (Real.exp_log hmpos).symm
      rw [hmL, ← Real.exp_log h12e, ← Real.exp_add]
      apply Real.exp_le_exp.mpr
      linarith
    linarith
  -- la terna (m+k, m, 2m)
  have hsubk : m + k + m - 2 * m = k := by omega
  have hmem : ((m + k, m, 2 * m) : ℕ × ℕ × ℕ) ∈ SothanaphanTriples C₁ C₂ ε := by
    simp only [SothanaphanTriples, Set.mem_setOf_eq]
    rw [hsubk, hlogn]
    refine ⟨?_, ?_, ?_, ?_, ?_, hlow, hupp⟩
    · push_cast; nlinarith
    · push_cast; nlinarith
    · push_cast; nlinarith
    · push_cast; nlinarith
    · exact fact_dvd_of_choose_dvd m k hdiv
  have hle := hB ⟨((m + k, m, 2 * m) : ℕ × ℕ × ℕ), hmem, rfl⟩
  simp only at hle
  omega

open scoped Topology in
/-- Corolario: el enunciado literal de `erdos_728` en google-deepmind/formal-conjectures @ ea8e3e19
(allí con `sorry`) también se deduce solo del teorema de Pomerance formalizado. -/
theorem fc_erdos_728_of_pomerance :
    ∀ᶠ ε : ℝ in 𝓝[>] 0, ∀ C > (0 : ℝ), ∀ C' > C,
      ∃ a b n : ℕ,
        0 < n ∧
        ε * n < a ∧
        ε * n < b ∧
        a ! * b ! ∣ n ! * (a + b - n)! ∧
        a + b > n + C * log n ∧
        a + b < n + C' * log n := by
  refine Filter.eventually_of_mem (Ioo_mem_nhdsGT (show (0 : ℝ) < 1 / 4 by norm_num)) ?_
  intro ε hε C hC C' hC'
  have hinf := sothanaphan_thm1_of_pomerance C C' (2 * ε) hC hC' (by linarith [hε.1])
      (by linarith [hε.2])
  obtain ⟨⟨a, b, n⟩, hmem, hne⟩ : ∃ x ∈ SothanaphanTriples C C' (2 * ε),
      x ≠ ((0, 0, 0) : ℕ × ℕ × ℕ) := by
    obtain ⟨x, hx⟩ := (hinf.diff (Set.finite_singleton ((0, 0, 0) : ℕ × ℕ × ℕ))).nonempty
    exact ⟨x, hx.1, hx.2⟩
  simp only [SothanaphanTriples, Set.mem_setOf_eq] at hmem
  obtain ⟨h1, h2, h3, h4, h5, h6, h7⟩ := hmem
  have hε0 : 0 < ε := hε.1
  have hn : 0 < n := by
    rcases Nat.eq_zero_or_pos n with h0 | h0
    · subst h0
      have ha : (a : ℝ) ≤ 0 := by simpa using h2
      have hb : (b : ℝ) ≤ 0 := by simpa using h4
      have ha0 : a = 0 := by exact_mod_cast le_antisymm ha (Nat.cast_nonneg a)
      have hb0 : b = 0 := by exact_mod_cast le_antisymm hb (Nat.cast_nonneg b)
      exact absurd (by rw [ha0, hb0]) hne
    · exact h0
  have hlog : 0 ≤ Real.log n := Real.log_nonneg (by exact_mod_cast hn)
  have hpos : (0 : ℝ) < ((a + b - n : ℕ) : ℝ) := lt_of_le_of_lt (by positivity) h6
  have hlt : n ≤ a + b := by
    have : 0 < a + b - n := by exact_mod_cast hpos
    omega
  have hcast : ((a + b - n : ℕ) : ℝ) = (a : ℝ) + b - n := by
    rw [Nat.cast_sub hlt]; push_cast; ring
  rw [hcast] at h6 h7
  have hnr : (0 : ℝ) < n := by exact_mod_cast hn
  refine ⟨a, b, n, hn, ?_, ?_, h5, ?_, ?_⟩
  · nlinarith
  · nlinarith
  · linarith
  · linarith

end PuenteC6

#print axioms PuenteC6.sothanaphan_thm1_of_pomerance
#print axioms PuenteC6.fc_erdos_728_of_pomerance

/-
Auditoría C6 (Erdős #728) — archivo NUEVO de Claude; no modifica las pruebas originales.
Proyecto: plby/lean-proofs @ 8822f7ddef30fadbd92e1c6ab4ed897af356af5e, src/v4.24.0
(Lean v4.24.0, Mathlib f897ebcf72cd16f89ab4577d0c826cd14afaafc7).
-/
import ErdosProblems.Erdos728b
import ErdosProblems.Erdos728p

open Real
open scoped Nat Topology

-- 1. Axiomas de los teoremas relevantes
#print axioms Erdos728b.erdos_728
#print axioms Erdos728b.erdos_728_fc
#print axioms Erdos728p.theorem_1_1
#print axioms Erdos728p.theorem_1_2

-- 2. Enunciado copiado literalmente de google-deepmind/formal-conjectures @ ea8e3e19,
--    FormalConjectures/ErdosProblems/728.lean (allí termina en `sorry`).
--    Si el término `Erdos728b.erdos_728_fc` cierra este enunciado, ambos coinciden (salvo
--    igualdad definicional comprobada por el núcleo).
theorem fc_erdos_728_check :
    ∀ᶠ ε : ℝ in 𝓝[>] 0, ∀ C > (0 : ℝ), ∀ C' > C,
      ∃ a b n : ℕ,
        0 < n ∧
        ε * n < a ∧
        ε * n < b ∧
        a ! * b ! ∣ n ! * (a + b - n)! ∧
        a + b > n + C * log n ∧
        a + b < n + C' * log n :=
  Erdos728b.erdos_728_fc

#print axioms fc_erdos_728_check

-- 3. Enunciados exactos, para el informe de alcance
#check @Erdos728b.erdos_728
#print Erdos728b.good_triples
#check @Erdos728p.theorem_1_2
#print Erdos728p.bad_set_intrinsic_1_2
#print Erdos728p.K_small
#check @Erdos728p.theorem_1_1
#print Erdos728p.property_thm_1_1

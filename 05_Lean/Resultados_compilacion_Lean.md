# Resultados de compilación Lean 

Ejecutado por Claude (Opus 5.5) en Claude Code, Windows 10 Pro, 4 núcleos y 16 GB de RAM.
Salidas literales: `lean_logs/`. Archivos de auditoría nuevos: `lean_auditoria/`. Comandos: `Registro_comandos.log`.

## Entorno común

| Herramienta | Estado previo | Acción | Versión |
|---|---|---|---|
| Git | Instalado | — | 2.56.1.windows.1 |
| Elan | No instalado | Instalado con el script oficial `elan-init.ps1` (`-NoPrompt $true -DefaultToolchain none`) | elan 4.4.0 |
| Lean / Lake | No instalados | Instalados por Elan desde `lean-toolchain` de cada proyecto | 4.24.0, 4.29.1 y 4.29.0-rc8 (en secuencia) |
| Mathlib | — | `lake exe cache get` (caché oficial precompilada; no se recompiló Mathlib) | según `lake-manifest.json` de cada proyecto |

**Fidelidad a los originales.** Las dependencias se clonaron con `--depth 1` exactamente en los commits fijados por cada `lake-manifest.json`; el script `shallow_deps.py` comprueba `HEAD == rev` paquete por paquete. Para que Lake descargara la versión de ProofWidgets se añadió la etiqueta de su release (`git fetch --depth 1 origin tag …`), sin cambiar el commit. No se modificó ningún archivo `.lean` original. Las huellas SHA-256 de las fuentes compiladas están en `lean_logs/huellas_fuentes_*.txt`.

**Adaptaciones de entorno (no de pruebas).**
1. El límite de 260 caracteres de las rutas de Windows impidió desempaquetar algunos `.olean` de Mathlib. Los intentos 1 y 2 fallaron por ese motivo: `lean_logs/build_C6_v4.24.0_intento1_MAX_PATH.log` y `…_intento2_subst.log`. El proyecto se trasladó a una ruta corta temporal, `C:\lnx\…`, con fuentes idénticas por SHA-256.
2. El disco estaba casi lleno: 11 GB libres al inicio y 0 bytes en un momento. Los tres entornos se instalaron uno tras otro y cada uno se borró antes del siguiente. Durante el desempaquetado de v4.29.1, 3531 archivos fallaron por falta de espacio; se liberó espacio, se repitió el desempaquetado (911 archivos pendientes) y se comprobó que Mathlib quedaba completo antes de compilar.

---

## C6 — Erdős #728

| Campo | Resultado |
|---|---|
| Artefacto original indicado | `plby/lean-proofs`, `src/v4.24.0/ErdosProblems/Erdos728p.lean` (6300 líneas, SHA-256 `683cd45d…7e9ab0c`) |
| Artefacto adicional necesario | `src/v4.24.0/ErdosProblems/Erdos728b.lean` (1422 líneas): la prueba de Aristotle que describe Sothanaphan (2026, §6) |
| Commit | `8822f7ddef30fadbd92e1c6ab4ed897af356af5e` (15-sep-2026) |
| Entorno | Lean 4.24.0 (`797c613e`), Lake 5.0.0, Mathlib `f897ebcf72cd16f89ab4577d0c826cd14afaafc7` y dependencias del manifiesto |
| Comandos | `lake exe cache get`; `lake build ErdosProblems.Erdos728p ErdosProblems.Erdos728b`; `lake env lean audit/Audit_C6.lean`; `lake env lean audit/Puente_Pomerance_Sothanaphan.lean` |
| Compilación | **Exitosa**: `Build completed successfully (7352 jobs)`, 23 min 20 s (≈1387 s por módulo, en paralelo) |
| Advertencias | 16 en total. `Erdos728p`: 14 de API obsoleta (`List.get!`, `Nat.Icc_succ_left`, `Nat.dvd_sub'`). `Erdos728b`: 2 de estilo (`open Classical`, `maxHeartbeats` sin ámbito). Ninguna afecta a la validez. |
| Axiomas | Los cuatro teoremas dependen solo de `[propext, Classical.choice, Quot.sound]`; no hay `sorryAx` (ver `Auditoria_axiomas.txt`) |

### Correspondencia con los enunciados originales

| Teorema Lean | Enunciado exacto (salida de `#check`/`#print`) | Comparación |
|---|---|---|
| `Erdos728b.erdos_728` | ∀ C ε, 0<C → 0<ε → ε<1/2 → `good_triples C ε` es infinito, con εn ≤ a ≤ (1−ε)n, εn ≤ b ≤ (1−ε)n, a!b! ∣ n!(a+b−n)! y a+b > n + C log n | Más débil que el teorema 1 de Sothanaphan: **falta la cota superior** a+b−n < C′ log n |
| `Erdos728b.erdos_728_fc` | Enunciado de Formal Conjectures: ∀ᶠ ε en 𝓝[>]0, ∀ C>0, ∀ C′>C, ∃ a b n, 0<n, εn<a, εn<b, divisibilidad, C log n < a+b−n < C′ log n | El núcleo **acepta `erdos_728_fc` como prueba del enunciado copiado literalmente** de `formal-conjectures@ea8e3e19` (`fc_erdos_728_check`). Es más débil que Sothanaphan: una sola terna por (ε, C, C′), solo para ε pequeño y **sin a,b ≤ (1−ε)n** |
| `Erdos728p.theorem_1_2` | El conjunto de m ≤ x con algún k ≤ ⌊exp(0,5·√log m)⌋ tal que C(m+k,k) ∤ C(2m,m) tiene densidad nula | Versión del teorema 2 de Pomerance (2026) **con 0,5 en lugar de 0,8**: más débil que el publicado, pero suficiente para #728 |
| `Erdos728p.theorem_1_1` | Densidad nula del conjunto de m con algún k ≤ ⌊0,7·log m⌋ tal que (m+k)!/m! ∤ C(2m,m) | Caso η = 0,7 del teorema 1 de Pomerance (η < 1/log 4) |

**Diferencia de alcance clave.** Ningún teorema original enuncia literalmente el teorema 1 de Sothanaphan, que pide infinitas ternas, εn ≤ a,b ≤ (1−ε)n y la ventana bilateral C₁ log n < a+b−n < C₂ log n. El archivo que el expediente identificó como «prueba de #728» (`Erdos728p`) formaliza la **prueba externa de Pomerance**, no la prueba de la IA.

### Puente nuevo verificado (aporte de este cierre; no es una prueba original)

`lean_auditoria/Puente_Pomerance_Sothanaphan.lean` importa **solo** `Erdos728p` y demuestra:

- `PuenteC6.sothanaphan_thm1_of_pomerance`: el teorema 1 de Sothanaphan **completo**, a partir de `Erdos728p.theorem_1_2`;
- `PuenteC6.fc_erdos_728_of_pomerance`: el enunciado de Formal Conjectures, también a partir de Pomerance.

Ambos dependen solo de `[propext, Classical.choice, Quot.sound]`. La compilación final tardó 1 min 24 s, tras 4 iteraciones documentadas en `Registro_comandos.log`. Con esto queda verificada formalmente la implicación «Pomerance ⇒ #728» que X4.1 sostenía solo por escrito (anexo C), en la versión formalizada de Pomerance y sin depender del código de Aristotle.

**Alcance exacto de la verificación C6.** Queda verificado:

- que las pruebas Lean publicadas compilan en su versión original sin axiomas injustificados;
- que `erdos_728_fc` prueba el enunciado de Formal Conjectures;
- que el teorema de Pomerance formalizado implica el teorema 1 de Sothanaphan.

No queda verificado:

- que la formalización de Pomerance reproduzca línea por línea su artículo (usa 0,5);
- que algún especialista externo haya comprobado la correspondencia formal–informal;
- la novedad.

**Clasificación: Verificada** (compilación y axiomas). **Verificada parcialmente** (correspondencia con el problema original).

---

## C3 — Erdős #1051

| Campo | Resultado |
|---|---|
| Artefacto original | Prueba Lean de K. Barreto publicada en el foro (`erdosproblems.com/forum/thread/1051#post-3931`, 30-ene-2026) como enlace `live.lean-lang.org` con el código comprimido. Recuperada y descomprimida: 803 líneas, SHA-256 `84764699…3e84` (`lean_auditoria/fuentes_recuperadas/`). Formal Conjectures remite a ese hilo; su propio archivo `1051.lean` termina en `sorry` y **no** es la prueba. |
| Versión curada compilada | `plby/lean-proofs@8822f7dd`, `src/v4.29.1/ErdosProblems/Erdos1051.lean` (917 líneas, SHA-256 `244023bf…09ab0c`). Añadida el 11-may-2026 y depurada el 21–22-may-2026. El enunciado del teorema principal es **idéntico** al del foro. |
| Entorno | Lean 4.29.1 (`f72c35b3`), Mathlib v4.29.1 (`5e932f97`), dependencias del manifiesto |
| Comandos | `lake exe cache get`; `lake build ErdosProblems.Erdos1051`; `lake env lean audit/Audit_C3.lean`; `lake env lean audit/Erdos1051_forum_original.lean` |
| Compilación (versión curada) | **Exitosa**: `Build completed successfully (8248 jobs)`, 2 min 36 s (módulo: 138 s), **sin advertencias** |
| Compilación (original del foro, en v4.29.1) | **Falla** por un único error de API en la línea 69 (cambio de firma de `Finset.prod_eq_mul_prod_diff_singleton`). Era esperable, porque el original se escribió para Lean/Mathlib ≈ v4.27.0 (`sources.yaml`). Véase la fila siguiente. |
| Compilación (original del foro, en su toolchain v4.27.0) | **Exitosa**: `lake env lean Erdos1051_forum_original.lean` en un proyecto mínimo con Lean 4.27.0 (`db93fe16`) y Mathlib v4.27.0 (`a3a10db0`, dependencias según el manifiesto de Mathlib en esa etiqueta), sin errores ni advertencias, 4 min 2 s. `erdos_1051_irrational`: `[propext, Classical.choice, Quot.sound]`. Registro: `lean_logs/C3_original_foro_v4.27.0.log`. |
| Axiomas | `erdos_1051_irrational`: `[propext, Classical.choice, Quot.sound]` |

**Enunciado formal compilado:**

```
erdos_1051_irrational : ∀ (a : ℕ → ℕ), StrictMono a → (∀ n, 0 < a n) →
  1 < Filter.liminf (fun n => (a n : ℝ) ^ (1 / 2 ^ n)) atTop →
  Irrational (∑' n, 1 / ((a n : ℝ) * (a (n+1) : ℝ)))
```

**Correspondencia con el problema original** (erdosproblems.com/1051 y Formal Conjectures `erdos_1051`):

| Aspecto | Problema / Formal Conjectures | Prueba Lean | Efecto |
|---|---|---|---|
| Dominio | Enteros 1 ≤ a₁ < a₂ < … (FC: `ℕ → ℤ`) | `ℕ → ℕ`, positivos | Equivalente en el caso relevante: una sucesión entera estrictamente creciente es positiva desde algún índice, y la cola decide la irracionalidad |
| Índice inicial | n ≥ 1 | n ≥ 0 | Sin efecto |
| liminf | Incluye liminf = ∞ (FC lo toma en `EReal`) | liminf en ℝ | **Diferencia real de alcance.** En Mathlib el liminf real de una sucesión no acotada vale 0, así que la hipótesis `1 < liminf` es falsa cuando liminf = ∞. Se demostró en Lean con `ejemplo_fuera_de_alcance`: aₙ = 2^(2ⁿ(n+1)) cumple la condición de Erdős (aₙ^(1/2ⁿ) = 2ⁿ⁺¹ → ∞) pero no la hipótesis del teorema formal |

**Alcance exacto de la verificación C3.** Queda verificado:

- que la versión curada de la prueba de Barreto compila en su versión declarada sin axiomas injustificados;
- que demuestra la irracionalidad para sucesiones naturales positivas estrictamente crecientes con 1 < liminf aₙ^(1/2ⁿ) < ∞;
- que la versión original del foro tiene el mismo enunciado y compila en Lean/Mathlib v4.27.0 sin axiomas injustificados.

No queda verificado:

- el caso liminf = ∞ (excluido por la formalización);
- la equivalencia literal con el enunciado de Formal Conjectures;
- la fidelidad a la prueba de Aletheia. La prueba Lean es de un coautor humano (Barreto) y, según Feng et al. (nota 3), el artículo usa una ejecución distinta del modelo.

**Clasificación: Verificada** (compilación y axiomas de la versión curada). **Verificada parcialmente** (correspondencia: cubre el caso finito, no el infinito).

---

## C7 — Problema 8a de Anderson

| Campo | Resultado |
|---|---|
| Artefacto original | `frenzymath/Anderson-Conjecture`, único commit `b8bd37b72ced46bb2d52fef583b8656a29019d3c` (4-abr-2026), generado con Archon según su README. 44 archivos `.lean`, ≈19 500 líneas. Huellas: `lean_logs/huellas_fuentes_C7.txt`. Repositorio localizado en este cierre: X4.1 lo citaba como `andersonrepo2026` sin entrada bibliográfica. |
| Entorno | Lean 4.29.0-rc8, Mathlib v4.29.0-rc8 (`698d2b68`), dependencias del manifiesto en sus commits |
| Comandos | `lake exe cache get`; `lake build Anderson Challenge`; `lake env lean Audit_C7.lean` |
| Compilación | **Exitosa**: `Build completed successfully (2707 jobs)`, 12 min 27 s |
| Advertencias | 1: `Challenge.lean: declaration uses 'sorry'`. Es la plantilla intencional del enunciado para Comparator; no forma parte de la prueba. Ningún archivo de `Anderson/` contiene `sorry` (búsqueda textual). |
| Axiomas | `main_theorem`: `[propext, Classical.choice, Quot.sound]` |
| Comparator | **No ejecutado (bloqueado):** requiere `landrun`, un aislamiento (sandbox) solo para Linux. Se usó como sustituto parcial `challenge_statement_check`: las definiciones y el enunciado de `Challenge.lean` se copian literalmente en otro espacio de nombres y el núcleo acepta `main_theorem` como prueba de ellos. Esto cubre la comparación de enunciados y axiomas, pero no el aislamiento ni la exportación independiente que hace Comparator. |

**Enunciado:** existe un anillo `R : Type` conmutativo, local y noetheriano que es débilmente cuasi-completo y no cuasi-completo. Las definiciones coinciden con las definiciones 1.1 de Anderson (2014) transcritas en `Challenge.lean`.

**Correspondencia con el problema original.** El problema 8a pregunta si un anillo débilmente cuasi-completo es cuasi-completo; un contraejemplo noetheriano local responde negativamente. La traducción es directa. Las definiciones de `Challenge.lean` no se cotejaron con el texto de Anderson (2014) ni con Cahen et al. (2014), que no se consultaron. La correspondencia la revisaron los autores, no especialistas externos.

**Alcance exacto.** Queda verificado que el proyecto de los autores compila en su versión original, que `main_theorem` no usa axiomas injustificados y que prueba el enunciado de `Challenge.lean`. No queda verificado:

- el cotejo con las definiciones del artículo de Anderson;
- la ejecución de Comparator;
- la novedad (N2/N0, que es una cuestión distinta).

**Clasificación: Verificada** (compilación, axiomas, enunciado de Challenge). **Verificada parcialmente** (correspondencia con el problema original).

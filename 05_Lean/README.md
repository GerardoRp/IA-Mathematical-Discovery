# Repetir las comprobaciones formales

Se requieren Git, Elan (gestor de Lean), Lake (incluido con Lean) e Internet para dependencias. Instale Elan según https://lean-lang.org/lean4/doc/quickstart.html. Recomendamos Linux o WSL por las rutas largas y el espacio de Mathlib. Se conservan los commits y manifiestos originales; no actualice las dependencias.

Ejecute desde la raíz de este repositorio en Bash; use una carpeta corta con suficiente espacio. Los comandos siguientes reconstruyen los proyectos de terceros sin publicarlos aquí. No son una nueva compilación certificada: corresponden a los registros de X4.2, adaptados para esta estructura.

```bash
ROOT="$PWD"
mkdir -p lean_trabajo
cd lean_trabajo
git clone https://github.com/plby/lean-proofs.git
cd lean-proofs
git checkout 8822f7ddef30fadbd92e1c6ab4ed897af356af5e
cd src/v4.24.0
lean --version
lake exe cache get
lake build ErdosProblems.Erdos728p ErdosProblems.Erdos728b
lake env lean "$ROOT/05_Lean/lean_auditoria/Audit_C6.lean"
lake env lean "$ROOT/05_Lean/lean_auditoria/Puente_Pomerance_Sothanaphan.lean"
```

C6: Lean 4.24.0; el puente acredita la implicación a partir de la formalización de Pomerance, no la prueba de Aristotle ni su novedad.

```bash
cd "$ROOT/lean_trabajo/lean-proofs/src/v4.29.1"
lean --version
lake exe cache get
lake build ErdosProblems.Erdos1051
lake env lean "$ROOT/05_Lean/lean_auditoria/Audit_C3.lean"
```

C3: Lean 4.29.1, versión curada. El enunciado excluye el caso liminf infinito. Para repetir también la compilación de la versión original de foro (Lean 4.27.0), recupere el código publicado por Barreto en https://www.erdosproblems.com/forum/thread/1051#post-3931 o copie `Erdos1051_forum_original.lean` de la carpeta `05_Lean/lean_auditoria/fuentes_recuperadas/` de la entrega completa. Su SHA-256 es `84764699c030d362c9e513095ad49ec77eba7bcdc78986d1564c140ead0b3e84`.

```bash
cd "$ROOT/lean_trabajo"
mkdir -p c3orig
cd c3orig
cp "$ROOT/05_Lean/lean_auditoria/c3orig_lean-toolchain" lean-toolchain
cp "$ROOT/05_Lean/lean_auditoria/c3orig_lakefile.toml" lakefile.toml
cp "$ROOT/05_Lean/lean_auditoria/c3orig_lake-manifest.json" lake-manifest.json
# Coloque Erdos1051_forum_original.lean aquí antes de continuar.
sha256sum Erdos1051_forum_original.lean
lake exe cache get
lake env lean Erdos1051_forum_original.lean
```

C7:

```bash
cd "$ROOT/lean_trabajo"
git clone https://github.com/frenzymath/Anderson-Conjecture.git
cd Anderson-Conjecture
git checkout b8bd37b72ced46bb2d52fef583b8656a29019d3c
lean --version
lake exe cache get
lake build Anderson Challenge
lake env lean "$ROOT/05_Lean/lean_auditoria/Audit_C7.lean"
```

C7: Lean 4.29.0-rc8. El `sorry` de Challenge.lean pertenece a la plantilla, no a `main_theorem`. El sustituto de Comparator prueba la correspondencia con la plantilla, no el aislamiento del comparador ni la fidelidad de las definiciones al artículo original. Comparator no se ejecutó en la entrega.

## Qué revisar

- Commits y huellas originales: `lean_logs/huellas_fuentes_*.txt`.
- Los teoremas auditados dependen solo de `propext`, `Classical.choice`, `Quot.sound`; no de `sorryAx`.
- Consulte `Resultados_compilacion_Lean.md` para las advertencias y diferencias de alcance, y `Auditoria_axiomas.txt` para el resultado previo. Los logs incluidos son referencias históricas; algunas rutas personales se generalizaron y se excluyó la bitácora de comandos interna.
- Si la caché falla, revise espacio, versiones y dependencias fijadas. No modifique las pruebas originales para hacerlas compilar sin documentarlo. No interprete un fallo de instalación como una refutación matemática.

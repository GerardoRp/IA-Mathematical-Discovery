# Inteligencia artificial y generación de nuevo conocimiento matemático

Equipo Tornado, Investigación en Matemáticas Aplicadas y Computación, FES Acatlán, UNAM. El artículo y las matrices completas se entregan por separado.

## 1. Requisitos y ejecución

Python 3.10 o posterior, conexión a Internet para obtener las dos entradas externas (o sus copias originales) y `pip`.

Desde la raíz del repositorio, en PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe reproducir.py
```

En Linux/macOS/WSL:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python reproducir.py
```

El ejecutor descarga dos archivos de origen con commits fijados y verifica sus SHA-256 antes de ejecutar los cuatro scripts principales. Compara los cinco archivos de salida con las referencias archivadas. Si no hay conexión, copie `n8_size512.txt` y `firstproof_grading_bench.jsonl` de `04_Reproducibilidad/` de la entrega X4.2 a la carpeta homónima de este repositorio, y ejecute `reproducir.py --sin-descarga`. No sustituya datos con versiones distintas. En Windows, si no dispone de `py`, use `python` para crear el entorno.

## 2. Qué ejecuta cada script

| Script (en `04_Reproducibilidad/`) | Comprobación |
| --- | --- |
| `recalcular_X4.py` | Hipótesis, datos faltantes, escenarios de sensibilidad y controles de las matrices. La base X3 y Cambios_X4 son entradas necesarias para los controles históricos del programa original. |
| `verificar_matematicas.py` | Cap set de 512 puntos (C2), aritmética de la ecuación (2.2) de distancia unitaria (C4) y equivalencia factorial/binomial en un dominio finito (C6). |
| `recalcular_complementos.py` | Conteos de First Proof R2/R3 y FirstProofGradingBench. |
| `verificar_adicional_X4_1.py` | Cota racional de π, controles finitos de valoraciones/acarreos y comparación de 150 celdas transcritas de First Proof R3. |
| `verificacion_independiente.py` | Opcional: enumeración exhaustiva de ternas de C2, cota alternativa de π y controles ampliados de C6. Es una comprobación automatizada alternativa. |

Para ejecutar la comprobación extensa, utilice Python 3.11 o posterior e instale `requirements-extra.txt` y añada `--exhaustiva` al comando `reproducir.py`. Requiere más cómputo; los tiempos dependen del equipo.

## 3. Resultados esperados

- Hipótesis exploratoria: C4 y C6 cumplen (2/5); corpus ampliado 2/6. N1 de C6 es provisional; excluir V-EXT parcial o recodificar C6 a N2 deja solo C4.
- Datos faltantes: 27/120 y 31/144, respectivamente.
- FunSearch: 512 vectores, 130 816 pares, ninguna violación, ningún punto agregable. Esto acredita maximalidad por inclusión, no optimalidad global.
- C4: margen racional positivo en la ecuación (2.2), no verificación de toda la prueba.
- C6: 22 940 equivalencias comprobadas en un dominio finito y 220 260 controles de valoraciones y acarreos; no prueban infinitud.
- First Proof R2: 17/39 dictámenes favorables; R3: máximo 9 soluciones, 7 bajo criterio estricto. 150 valores cotejados entre transcripciones sin discrepancias; el cotejo documental directo previo se registra aparte.

Los archivos se generan en `04_Reproducibilidad/`. Los resultados de referencia se conservan en `04_Reproducibilidad/resultados_esperados/`.

## 4. Lean

La reproducción de las formalizaciones C3, C6 y C7 es independiente de Python. Véase [instrucciones de Lean](05_Lean/README.md), [informe de compilación](05_Lean/Resultados_compilacion_Lean.md) y los archivos `.lean` de auditoría. No se reproducen las generaciones originales de los modelos.

## 5. Datos y procedencia

- Codificación y descripciones: datos del estudio; procedencia y estado de validación conservados.
- Libro de códigos, diccionario y bibliografía de cotejo: `02_Evidencia/` (la matriz Excel se entrega aparte).
- FunSearch: [repositorio original, commit cc53f274](https://github.com/google-deepmind/funsearch/tree/cc53f274237d7ab05c19df939edbc1f9616a7c19), `cap_set/n8_size512.txt`.
- FirstProofGradingBench: [repositorio original, commit ef3fcc8e](https://github.com/Slim205/pseudo-formalization/tree/ef3fcc8eeadb7dbe2277a612ab0cbc3213e95303), `data/firstproof_grading_bench.jsonl`. Las 24 anotaciones son una consolidación automatizada de informes; no constituyen 24 refutaciones. El CSV de categorías conserva los identificadores, localizadores y clasificaciones; se omiten los extractos y descripciones literales de terceros y la justificación narrativa, que permanecen en la entrega completa. Los conteos no se alteran.
- First Proof R2/R3: datos transcritos de las publicaciones citadas en cada CSV. Las comprobaciones de transcripción no sustituyen revisión de los originales.
- Los archivos externos se descargan en local, no se redistribuyen en el repositorio. La prueba original de C3 publicada en el foro tampoco se incluye; se documenta cómo recuperarla y cotejar su huella.

**Alcance:** este paquete permite recalcular los resultados computacionales incluidos a partir de los datos registrados y repetir las auditorías formales documentadas. No valida automáticamente la codificación de fuentes, la novedad histórica, las interpretaciones ni la equivalencia formal-informal. No incluye el historial de borradores ni vuelve a generar el artículo o las figuras.

## Prueba de este paquete

Los cuatro scripts principales se ejecutaron en Python 3.13.5 con mpmath 1.3.0 y las copias originales de las dos entradas externas, verificadas por SHA-256. Las cinco salidas coincidieron con las referencias.

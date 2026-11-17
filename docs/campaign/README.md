# campaign/ — la evidencia de este PDF, congelada

**No se edita.** Son los bytes exactos de los que salieron las figuras y tablas
que este documento incluye. La copia de trabajo vive en el banco
(`fugue/runs/`), es la que leen `gen` y el `--resume` del banco, y puede migrar
de esquema cuando la herramienta cambie. Ésta no.

| | |
| --- | --- |
| Grupos | 504 (`master_groups.csv`) |
| Trabajos individuales | 3078 (`master_individual.csv`) |
| Experimentos | 17 (E01--E17) |
| Estrategias | `seq`, `mp`, `ray`, `unified_model` |
| GPUs | Tesla T4 (16 GB) y NVIDIA L4 (24 GB), en GCP |
| Medido | 2026-08-04 a 2026-08-16 |

## Procedencia

Las huellas son lo que hace verificable este archivo: prueban que los datos que
alguien tiene enfrente son los que produjeron las figuras del documento.

| | |
| --- | --- |
| `master_groups.csv` | `sha256:dcd0772701f83aedbe74cceae6104c309acbd6b287e7963d25b34a8cba225285` |
| `master_individual.csv` | `sha256:3cc6e07b9482533e7a527a866409838b3be434b71093b6f34509f82ec118b7b6` |

Para regenerar una figura o una tabla de este documento: clonar el banco al
lado de este repositorio (o indicar su ubicación con `FUGUE_DIR`), comprobar
que sus `runs/master_*.csv` tienen estas huellas y correr `uv run gen preview`
(ver el README de la raíz). El capítulo «Disponibilidad del código y los
datos» da la dirección del banco. Las figuras publicadas están además
archivadas tal cual en `figs/`, y las tablas en `paper/src/`, de modo que
verificar no exige re-renderizar.

## Por qué existe esta copia

Porque la evidencia de una tesina no debería depender de una herramienta que
sigue moviéndose. Cuando se archivó, estos CSV ya estaban **dos columnas atrás
del esquema que el banco escribe**: `gpu_compute_mode` y `head_overhead_mb`
se agregaron después de la campaña. Hoy es inocuo ---ninguna de las dos se lee
al generar figuras, sólo se escriben--- pero es la segunda vez que el esquema se
mueve por debajo de estos datos, y la primera dejó una columna con un nombre que
el código nuevo ya no leía.

## La otra medición

`docs/s1/` tiene aparte el sondeo del tope de MPS, que es la única corrida
posterior a la campaña y no forma parte de estos archivos.

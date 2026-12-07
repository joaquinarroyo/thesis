# campaign/ — la evidencia de este PDF, congelada

**No se edita.** Son los bytes exactos de los que salieron las figuras y tablas
que este documento incluye. La copia de trabajo vive en el banco
(`fugue/runs/`), es la que leen `gen` y el `--resume` del banco, y puede migrar
de esquema cuando la herramienta cambie. Ésta no.

Se actualizó el 2026-11-25 para incluir los cambios que describe
`fugue/runs/README.md`: las dos re-mediciones (el HPO del Modelo Unificado en la
T4 y la ablación en la L4) y el conteo de muestras del Modelo Unificado en E07 y
E08.

| | |
| --- | --- |
| Grupos | 540 (`master_groups.csv`) |
| Trabajos individuales | 3312 (`master_individual.csv`) |
| Experimentos | 17 (E01--E17) |
| Estrategias | `seq`, `mp`, `ray`, `unified_model` |
| GPUs | Tesla T4 (16 GB) y NVIDIA L4 (24 GB), en GCP |
| Medido | 2026-08-04 a 2026-09-08, y 2026-11-24 a 2026-11-25 |

## Procedencia

Las huellas son lo que hace verificable este archivo: prueban que los datos que
alguien tiene enfrente son los que produjeron las figuras del documento.

| | |
| --- | --- |
| `master_groups.csv` | `sha256:4a6f2ae0faa0cf1f29e192e4899f9bdcefd55b06caef9c8f92a3b2a6ca5aa3dc` |
| `master_individual.csv` | `sha256:a0f690969e307a1ae2e1e48c69494dd53f5e133b3183a9fc80742b2685c65fe5` |

Para regenerar una figura o una tabla de este documento: `uv run gen preview`
(ver el README de la raíz), que lee `data/` y no esta carpeta. Desde el
2026-12-07 `data/` tiene una versión posterior de los mismos CSV, más
`ram_profiles.json`; su README da las huellas y el commit de fugue. El capítulo «Disponibilidad del código y los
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
que no forma parte de estos archivos.

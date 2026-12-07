# data/ — los resultados que lee `gen`

Copia de los archivos de fugue de los que `gen` dibuja las figuras y calcula
las tablas. Un render no lee nada fuera de este repositorio: ni `FUGUE_DIR` ni
una copia de fugue al lado.

| Archivo | En fugue | sha256 |
| --- | --- | --- |
| `master_groups.csv` | `runs/master_groups.csv` | `b53c321cb2c2c12d165fab6fd74aea3d3e51e4ecbbb1288c4856461a4ceb829c` |
| `master_individual.csv` | `runs/master_individual.csv` | `5eb13a655e5ca0899748454348a24a4f62d1e287987a41381d13a8d2c2801b9a` |
| `ram_profiles.json` | `registry/ram_profiles.json` | `3fe238a1783c7b3cfd4e0e18bedfda1c4fd39cef329ad095ed665fc86cdc1e41` |

Copiados tal cual de fugue en el commit
`a3edf34a816cf8d1b75678c5b4828ded45dc92bf` (2026-12-05, «data(runs):
vram_steady_mb con el contexto de cada proceso, medido en las mismas VMs»).
`registry/ram_profiles.json` ya no existe en el main de fugue: esta copia es la
que vale para el documento.

No se editan a mano. Si cambian, se re-renderiza con `gen preview` y se
promueve con `gen promote`: el hash de estos archivos es parte de lo que
`gen/promoted.json` registra.

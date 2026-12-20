# src/data/ — las mediciones de la tesis

Los resultados de la campaña de la tesis. `gen` dibuja las figuras y calcula las
tablas a partir de estos archivos, y un render no lee nada fuera de este
repositorio. **Este directorio es la fuente de verdad**: fugue ya no versiona
resultados.

**No son un benchmark de referencia.** Son la campaña de una tesina de grado: 540
grupos sobre 17 experimentos, medidos del 3 al 5 de diciembre de 2026 en dos GPUs
concretas. Hay que leerlos como la evidencia de *esta* tesis, no como números de
referencia para otro hardware.

| | |
| --- | --- |
| Grupos | 540 (`master_groups.csv`): 432 en la T4, 108 en la L4 |
| Jobs individuales | 3312 (`master_individual.csv`) |
| Experimentos | 17 (E01–E17), definidos en `src/fugue_thesis/experiments.py` |
| Estrategias | `seq`, `mp`, `ray`, `unified_model` |
| GPUs | Tesla T4 (16 GB) y NVIDIA L4 (24 GB), en GCP |
| Medido | 2026-12-03 a 2026-12-05 |
| Herramienta | fugue `5d83141d` (PR #63), la misma para todas las filas |

| Archivo | sha256 |
| --- | --- |
| `master_groups.csv` | `b53c321cb2c2c12d165fab6fd74aea3d3e51e4ecbbb1288c4856461a4ceb829c` |
| `master_individual.csv` | `5eb13a655e5ca0899748454348a24a4f62d1e287987a41381d13a8d2c2801b9a` |

Vinieron de fugue (`runs/`, commit `a3edf34a816cf8d1b75678c5b4828ded45dc92bf`,
2026-12-05, «data(runs): vram_steady_mb con el contexto de cada proceso, medido
en las mismas VMs»), byte por byte, cuando fugue dejó de versionarlos.

No se editan a mano. Si cambian, se re-renderiza con `gen preview` y se promueve
con `gen promote`: el hash de estos archivos es parte de lo que
`src/gen/promoted.json` registra.

## Los dos archivos

**`master_groups.csv`**: una fila por *grupo*, es decir, una carga de trabajo
completa corrida por una estrategia con una configuración. Las comparaciones se
construyen sobre este archivo, porque lo que se compara es cuánto tarda el
conjunto entero, no un job aislado.

**`master_individual.csv`**: una fila por *job* dentro de esos grupos. Se usa
para las distribuciones y para el chequeo de paridad de accuracy.

Cada fila lleva el entorno en que se midió (`gpu_name`, `torch_version`,
`cuda_version`, `nv_driver_version`, `cpu_model`, `cpu_cores`) al lado de los
números que califica. No es redundancia: un speedup medido en una T4 con una
versión de torch no es comparable con uno medido en una L4 con otra, y sin esas
columnas las filas parecerían comparables sin serlo.

`compile_mode` dice en qué modo de `torch.compile` corrió una fila compilada, y
queda en blanco en una fila que no compiló. Todas las filas compiladas de acá son
`reduce-overhead`: el Modelo Unificado siempre compiló así, y las filas
compiladas de `seq`, `mp` y `ray` se volvieron a medir en ese modo (ver abajo).
Las columnas que agregó una versión posterior de la herramienta
(`compile_mode`, `head_overhead_mb` y `gpu_compute_mode` en grupos;
`compile_mode`, `split_id` y `train_frac` en jobs) quedan en blanco en las filas
medidas antes, salvo `compile_mode`, que se completó donde el modo se conoce.

`size` es la clase de tamaño de cada experimento. fugue la graba porque
`src/fugue_thesis/experiments.py` la declara en `record`; no es una columna
propia de la herramienta.

## Cómo se midieron

Cada fila sale de una corrida de la herramienta final (`5d83141d`), arrancada de
cero en dos VMs nuevas, una por serie, para que ninguna comparación mezcle
máquinas ni versiones:

- **T4**, la serie principal: E01–E15 con `seq`, `mp`, `ray` y `unified_model`,
  con y sin `torch.compile` (todas las filas compiladas en `reduce-overhead`),
  tres pasadas. n1-standard-8 (8 vCPU, Xeon @ 2.00 GHz, 30 GB) en
  `europe-west4-c`. Del 2026-12-03 06:20 al 2026-12-05 06:07 UTC.
- **L4**, la ablación del Modelo Unificado: E01, E06, E12, E15, E16 y E17, seis
  configuraciones cada uno, tres pasadas. g2-standard-8 (8 vCPU, Xeon @ 2.20 GHz,
  32 GB) en `europe-west6-b`. Del 2026-12-03 06:22 al 2026-12-04 15:40 UTC.

En las dos: Ubuntu 22.04, driver 610.57.04, Python 3.13.15, torch 2.11.0+cu130,
Ray 2.53.0 y los datasets descargados antes de la primera corrida. Las pasadas
van afuera y las celdas adentro. Cada celda corre sus K jobs a la vez
(`--max-parallel K`) con los workers de DataLoader de las campañas anteriores, y
las celdas de validación cruzada del Modelo Unificado toman los suyos de la regla
por loader.

Ninguna celda falló. Entre pasadas, el desvío estándar de `T_group` queda por
debajo del 4 % de la media de la celda, salvo `ray` con ASHA o HyperBand, cuya
poda decide cuánto entrena cada pasada (hasta 22 %).

### `vram_steady_mb`, reescrita el 5 de diciembre

La campaña grabó `vram_steady_mb` como lo que el allocator de PyTorch reservaba
después de la primera época. Eso dejaba afuera lo que cada proceso tiene fuera
del allocator (su contexto CUDA, los kernels cargados, los handles de las
librerías), que se paga una vez por proceso y es lo que separa un proceso por job
de un proceso por grupo. La herramienta lo mide desde el PR #67 de fugue. Estas
filas no se volvieron a correr: la columna se reescribió con mediciones en las
mismas dos VMs y versiones.

- `seq`, `mp`, `ray`: el pico reservado de cada job en la campaña, más lo que un
  proceso de ese experimento, ese corte de compilación y ese K tiene fuera del
  allocator, leído de NVML con K procesos vivos después de 30 pasos de
  entrenamiento. Con MPS, el servidor (28 MiB en la T4) se suma una vez por
  grupo, y un cliente tiene menos cuanto mayor es K, porque cada uno recibe
  100/K % de los SMs. En la T4, un proceso solo tiene 136–148 MiB (156–176
  compilado) y un cliente MPS, 48–102 (68–130).
- `unified_model`: el valor del grupo en una corrida de 2 épocas de la misma
  configuración con el PR #67, en la T4 para E01–E15 y en la L4 para la
  ablación. Su exceso sobre el pico reservado de la campaña (136–190 MiB en la
  T4, 148 para los ensembles de ResNet, lo mismo que midió la sonda para un
  proceso) es lo que verifica que el allocator reserva ahora lo mismo que
  entonces.
- Los grupos de un scheduler con poda suman los trials que pasaron de la primera
  época. Un trial detenido en la primera no tiene valor estable y ya no ocupa
  memoria.

Solo cambió esa columna. Las mediciones y los scripts están con las notas de
trabajo de la tesis (`references/feedback/13-11-2026/`, fuera del repo).

## Cómo leerlos

El speedup **no** se guarda. Se deriva al dibujar, como el `T_group` de `seq`
sobre el `T_group` de la estrategia comparada, dentro del mismo experimento y con
el mismo `compile`. Derivarlo en lugar de guardarlo evita que un speedup viejo
sobreviva a una corrección del tiempo del que sale.

Las columnas más usadas: `executor`, `compile`, `exp_id`, `T_group` (el makespan
del grupo), `throughput_group`, `energy_group`, `vram_peak_mb` y `max_parallel`.
`features` registra qué extensiones del Modelo Unificado estaban activas en esa
fila (`vf:1,s:1,fl:0` = forward vectorizado y streams activos, loss fusionada
apagada).

El esquema completo de los dos archivos, columna por columna, está en
[`skills/fugue-results/references/columns.md`](https://github.com/joaquinarroyo/fugue/blob/main/skills/fugue-results/references/columns.md)
de fugue. Describe la versión actual de la herramienta: las columnas que se
agregaron después de la campaña quedan en blanco acá (ver arriba).

## Cómo volver a correr la campaña

Con fugue y el plugin instalados como dice el skill `gpu-vm-hunt` (paso 5),
estas tres órdenes generan las mismas celdas que tienen estos archivos: 144
grupos por pasada en la T4 y 36 en la L4.

```bash
# T4, la serie principal: E01–E15, las cuatro estrategias, con y sin compilar.
# Los schedulers aplican solo a Ray y solo a las HPO (E12–E15).
fugue run --exp E01:E15 --exec seq mp ray unified_model \
    --compile both --compile-mode reduce-overhead \
    --scheduler fifo asha hyperband median --passes 3

# L4, la ablación: los peldaños de `ABLATION` en `src/fugue_thesis/experiments.py`.
fugue run --exp E01,E06,E12,E15,E16,E17 --exec unified_model --compile off \
    --features vf:0,s:0,fl:0 vf:1,s:0,fl:0 vf:1,s:1,fl:0 vf:1,s:1,fl:1 --passes 3
fugue run --exp E01,E06,E12,E15,E16,E17 --exec unified_model --compile on \
    --compile-mode reduce-overhead --features vf:1,s:0,fl:0 vf:1,s:0,fl:1 --passes 3
```

- `--compile-mode reduce-overhead` hace falta: el modo por defecto de fugue es
  `default`, y todas las filas compiladas de acá son `reduce-overhead`.
- Sin `--features`, el Modelo Unificado corre con todo encendido, y al
  compilar apaga los streams solo: eso da los `vf:1,s:1,fl:1` y
  `vf:1,s:0,fl:1` de la serie T4.
- La campaña corrió cada celda con sus K jobs a la vez. Es lo que hace fugue
  cuando no hay un perfil de RAM/VRAM medido para la placa; con uno, el
  estimador puede elegir menos, y `--max-parallel` no sirve para fijarlo
  porque K cambia de un experimento a otro. Lo mismo con los workers de
  DataLoader: `--num-workers` fija un solo valor para todas las celdas.
- `fugue validate` con los mismos flags revisa la orden antes de reservar la
  GPU, y `--resume` retoma una pasada cortada.

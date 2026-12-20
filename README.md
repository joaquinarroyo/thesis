# Tesina de Grado

**Desarrollo de estrategias para el entrenamiento paralelo de modelos neuronales
en GPUs individuales**

[Licenciatura en Ciencias de la Computación](https://dcc.fceia.unr.edu.ar) —
Facultad de Ciencias Exactas, Ingeniería y Agrimensura, Universidad Nacional de
Rosario.

- Autor: Joaquín Arroyo
- Director: Dr. Matías Gerard · Codirector: Dr. Leandro Vignolo

Este repositorio contiene **el documento** y `fugue_thesis`, el plugin de
[fugue](https://github.com/joaquinarroyo/fugue) con la campaña de la tesis, sus
resultados y los generadores de las figuras y tablas. fugue, la herramienta
experimental, vive en su propio repo; ver [fugue como plugin](#fugue-como-plugin).

## Licencia

El documento está bajo [CC BY 4.0](LICENSE): se puede compartir y adaptar
citando la fuente. El código de fugue va bajo MIT, en su repo.

## Estructura

| Ruta | Qué hay |
| --- | --- |
| `document/` | Fuente LaTeX. `main.tex` es la raíz; los capítulos y las tablas generadas están en `document/src/`. |
| `document/main.pdf` | **El documento compilado**, última versión. Es lo que se lee si no querés compilar nada. |
| `fugue_thesis/` | El plugin de fugue: los experimentos, modelos y datasets de la campaña. |
| `fugue_thesis/data/` | Los resultados de la campaña (cómo se midieron, en su README). |
| `fugue_thesis/gen/` | Generadores de las figuras y de las tablas con datos: `plots/` y `tables/`, un módulo por figura o por familia. |
| `fugue_thesis/figs/` | Figuras que compila el documento. Las escribe `gen promote` (ver abajo). |
| `preview/` | Lo que dibuja `gen preview`. No se versiona. |
| `references/papers/` | Bibliografía en PDF. |
| `references/examples/` | Tesinas de referencia, para formato y alcance. |
| `references/proposal.pdf` | Propuesta de tesina presentada. |
| `references/topic.pdf` | Definición del tópico. |
| `presentation/` | Presentación de la defensa. Vacía por ahora. |

## Compilar

```sh
./setup.sh          # instala tectonic si falta, y compila
```

Soporta **Linux y macOS**, que son los dos sistemas donde se trabaja esto.
Windows no, y el script se planta antes de tocar nada en vez de fallar a mitad.

La herramienta es [tectonic](https://tectonic-typesetting.github.io/): un
binario único que se baja los paquetes que el documento pide, en vez de exigir
una TeX Live completa de varios GB de la que este documento usa una fracción. A
mano, si preferís:

```sh
brew install tectonic                                # macOS
curl -fsSL https://drop-sh.fullyjustified.net | sh   # Linux (deja el binario en el cwd)

cd document && tectonic -X compile main.tex          # -> document/main.pdf
```

Sin `--outdir`: el PDF versionado vive en `document/`, al lado de sus fuentes, que
es donde tectonic lo deja. Mandarlo a otro lado deja una segunda copia que se
queda vieja sin que nada avise, y una lo hizo.

Resuelve la bibliografía y las pasadas necesarias solo; no hace falta el
`pdflatex` → `bibtex` → `pdflatex` → `pdflatex` a mano. Con una TeX Live ya
instalada, `latexmk -pdf main.tex` desde `document/` hace lo mismo.

La compilación emite warnings de fuentes (`rm-lmri9`, `zplmia`) y de
`\hbox` subllenos en la bibliografía. Son cosméticos y esperados.

`\graphicspath` apunta a `../fugue_thesis/figs/`, así que las imágenes se referencian por su
ruta dentro de esa carpeta: `\includegraphics{base_compile/speedup.png}`.

## Figuras y tablas

Las figuras y las tablas que requieren cálculo son derivadas de los resultados
de fugue. Se generan acá, con `fugue_thesis/gen/`, a partir de esos resultados,
que se versionan en `fugue_thesis/data/` (cómo se midieron, en su README). Las
tablas informativas ---hardware, modelos, conjuntos de datos, la lista de
experimentos--- se escriben a mano en el `.tex`.

```sh
uv sync                       # una vez: el entorno de los generadores
uv run gen preview            # dibuja todo en preview/, sin tocar lo oficial
uv run gen preview plots.speedup        # o un generador, o una figura sola
uv run gen promote            # copia lo previsualizado a fugue_thesis/figs/ y document/src/
uv run gen check              # lo oficial es lo que se promovió, de un solo render
```

`preview/` es para mirar: no se versiona, y cada `preview` dice qué cambió
contra la copia oficial. `promote` registra en `fugue_thesis/gen/promoted.json` el hash de
cada archivo y de los resultados de los que salió, y se niega a dejar copias
oficiales de dos renders distintos: mezclar renders es cómo el documento
termina citando números de una corrida y mostrando gráficos de otra.

Una figura o tabla nueva es un módulo en `fugue_thesis/gen/plots/` o
`fugue_thesis/gen/tables/` que declara sus `ARTIFACTS` y los dibuja en `render`,
más una línea en `fugue_thesis/gen/registry.py`. `gen check` falla si el
documento no la incluye.

## fugue como plugin

La campaña no vive en fugue: fugue no conoce la tesis, y la dependencia va en
un solo sentido, de este repo a fugue. `fugue_thesis` la agrega desde afuera con
la [API de plugins de fugue](https://github.com/joaquinarroyo/fugue#extending),
importando solo `fugue.api`:

- `fugue_thesis/catalogue.py` declara E01–E17 y la escalera de la ablación.
  Son datos: no importa fugue ni torch, así que `gen` lo lee para dibujar sin
  tener fugue instalado.
- `fugue_thesis/plugin.py` registra en fugue esos experimentos, los modelos
  (`lenet`, `mobilenet_v3_small`, `transformer`, `xlm_roberta`, `vgg16_cbam`)
  y los datasets (`cal_housing`, `wikitext`, `sst2`, `imagenette`,
  `flowers102`) que fugue ya no trae. Los nombra por ruta de import, así que
  registrarlos no importa torch.
- fugue lo carga por el entry point `fugue.plugins` de `pyproject.toml`
  (`thesis = "fugue_thesis.plugin"`), o con `FUGUE_PLUGINS=fugue_thesis.plugin`.

El extra `fugue` instala la versión de fugue fijada (`fugue-bench==0.2.0`,
desde PyPI) y las dependencias de esos modelos y datasets:

```sh
uv sync --extra fugue
uv run fugue list                            # E01–E17 junto a los de fugue
uv run fugue run --exp E01 --exec seq mp     # medir en una máquina con GPU NVIDIA
```

Los resultados de la campaña ya están en `fugue_thesis/data/`: no hace falta
volver a correrla para dibujar ni para compilar. En CI, el job `plugin` instala
el extra con torch para CPU y prueba el plugin contra el fugue fijado.

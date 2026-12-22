# thesis — guía del proyecto para agentes

Archivo neutral respecto del agente. `CLAUDE.md` apunta acá; no hay una segunda
copia que mantener en sync.

## Qué es

El documento de la Tesina de Grado *Desarrollo de estrategias para el
entrenamiento paralelo de modelos neuronales en GPUs individuales* —
[Licenciatura en Ciencias de la Computación](https://dcc.fceia.unr.edu.ar),
FCEIA, UNR.

Autor: Joaquín Arroyo · Director: Dr. Matías Gerard · Codirector: Dr. Leandro
Vignolo.

**Acá no hay código de la herramienta.** Esto es el documento LaTeX
(`document/`), la bibliografía (`references/`) y, en `src/`, todo el código:
el plugin con el que fugue corre la campaña (`src/fugue_thesis/`), sus
resultados (`src/data/`), los generadores de las figuras y tablas (`src/gen/`,
que no importan fugue) y las figuras que escriben (`src/figs/`). El código es
para uso propio, no se distribuye. La herramienta experimental es
[fugue](https://github.com/joaquinarroyo/fugue), en su repo; cómo la usa el
plugin está en [El plugin de fugue](#el-plugin-de-fugue).

El README es para quien llega al repo: de qué trata la tesina, dónde está el
documento y qué es fugue. Lo técnico —compilar, instalar, regenerar figuras—
va en este archivo.

## Estado

Escritura y revisión. Las campañas de benchmark están cerradas: el trabajo es
analizar resultados acumulados y escribir, no lanzar experimentos nuevos.

## Layout

| Ruta | Qué hay |
| --- | --- |
| `document/main.tex` | Raíz del documento. Ordena los capítulos con `\input`. |
| `document/src/` | Capítulos, y las tablas generadas (`table_*.tex`). |
| `document/preamble.tex`, `math_preamble.tex`, `settings.tex` | Preámbulo y estilo. |
| `document/tesina.bib` | Bibliografía. |
| `document/main.pdf` | El compilado, al lado de sus fuentes. |
| `src/figs/` | Figuras que compila el documento. Oficiales: las escribe `gen promote`. |
| `src/gen/` | Generadores. `plots/` y `tables/`, un módulo por figura o familia; `core/` es el dibujo y el cálculo; `campaign.py`, lo que la campaña fijó y los CSV no dicen. |
| `src/pyproject.toml`, `uv.lock` | El entorno del código: `uv sync` desde `src/`. |
| `src/data/` | Los resultados de la campaña, que lee `gen`. Fuente de verdad: fugue no los versiona. El README dice cómo se midieron. |
| `src/fugue_thesis/` | La campaña como plugin de fugue. `experiments.py` son datos (E01–E17 y la ablación) que lee `gen`; `plugin.py` registra en fugue los experimentos, los modelos y los datasets de la tesis (entry point `fugue.plugins`, extra `fugue`). |
| `src/gen/promoted.json` | Qué se promovió y de qué resultados. Lo escribe `promote`, lo lee `check`. |
| `src/preview/` | Lo que dibuja `gen preview`. Gitignoreado. |
| `src/tests/` | Tests de `src/gen/` y del plugin, con datos sintéticos: no necesitan los CSV. `test_plugin_with_fugue.py` prueba el plugin contra el fugue fijado; sin fugue se saltea, y en CI lo corre el job `plugin`. |
| `references/papers/` | Bibliografía en PDF. |
| `references/proposal.pdf`, `topic.pdf` | Propuesta de tesina y definición del tópico. |
| `presentation/` | Presentación de la defensa. Vacía por ahora. |

## Comandos

```bash
./setup.sh    # instala tectonic y uv si faltan, y el entorno de src/
cd document && tectonic -X compile main.tex   # -> document/main.pdf
```

tectonic es un binario único que se baja los paquetes que el documento
pide, en vez de una TeX Live completa. A mano:

```bash
brew install tectonic                                # macOS
curl -fsSL https://drop-sh.fullyjustified.net | sh   # Linux (deja el binario en el cwd)
```

tectonic resuelve la bibliografía y las pasadas solo. Con una TeX Live ya
instalada, `latexmk -pdf main.tex` desde `document/` hace lo mismo. La
compilación emite warnings de fuentes (`rm-lmri9`, `zplmia`) y de `\hbox`
subllenos en la bibliografía: son cosméticos y esperados.

Sin `--outdir`: el PDF versionado vive en `document/`, que es donde tectonic lo
deja. Mandarlo a otro lado deja una segunda copia que se queda vieja sin que
nada avise, y una lo hizo —durante dos días la raíz tuvo un build anterior a
las figuras que decía mostrar.

`\graphicspath` apunta a `../src/figs/`, así que las imágenes se referencian por su
ruta dentro de esa carpeta: `\includegraphics{base_compile/speedup.png}`, sin
prefijo.

## Figuras y tablas: se generan acá

Son derivadas de los resultados de fugue, y se generan en este repo con
`src/gen/`. Lo que entra en ese paquete es exactamente lo que el documento incluye:
no hay figuras de más, y `gen check` falla si una deja de citarse.

```bash
cd src
uv sync                          # el entorno del código
uv run gen list                  # cada artefacto y su estado
uv run gen preview [TARGET ...]  # dibuja en src/preview/ (no versionado)
uv run gen promote [TARGET ...]  # copia a src/figs/ y document/src/, y lo registra
uv run gen check                 # lo oficial es lo promovido, de un solo render

# Las compuertas, igual que en CI:
uv run ruff check . && uv run ruff format --check .
uv run mypy                      # estricto, sobre gen/ y tests/
uv run pytest
```

`TARGET` es un generador (`plots.speedup`), un artefacto
(`workload/speedup_cv`) o un tipo (`plots`, `tables`). `uv run python -m gen`
es lo mismo que `uv run gen`; desde la raíz, `uv run --project src gen`.

**De dónde leen.** De `src/data/`, en este repo: `master_groups.csv` y
`master_individual.csv`, que vinieron de fugue en el commit que dice
`src/data/README.md` y ahora se versionan solo acá. Un render no lee nada de fuera
del repo: no hay `FUGUE_DIR` ni se busca una copia de fugue al lado. No se
importa fugue: los experimentos y la escalera de la ablación salen de
`src/fugue_thesis/experiments.py`, que son datos, y el resto de lo que la campaña fijó
y los CSV no registran ---qué estrategia es el baseline, qué planificadores
podan, en qué GPU corrió cada estudio--- está escrito en `src/gen/campaign.py`. Hubo un script que importaba
`helpers.paths` de fugue por `sys.path` y se eliminó por atar los dos repos;
esto no repite eso.

**Qué se genera y qué no.** Las figuras, y las tablas que requieren cálculo
sobre los resultados. Las tablas informativas ---hardware, modelos, conjuntos de
datos, la lista de experimentos, la comparación con el trabajo original--- se
escriben a mano en el `.tex`.

**Preview y promote.** `preview` escribe en `src/preview/plots/` y
`src/preview/tables/` (las tablas, además, con un PDF suelto para mirarlas si hay
tectonic), y dice qué cambió contra la copia oficial. `promote` copia a la ruta
oficial ---la que referencia el `.tex`--- y anota en `src/gen/promoted.json` el hash
del archivo y el de los resultados. El riesgo real es **mezclar renders**:
figuras de una corrida con números citados de otra. Por eso `promote` se niega
a dejar copias oficiales de dos estados distintos de los resultados, y `check`
---que corre en CI sin los CSV--- falla si un archivo oficial no es el que se
promovió (editado a mano) o si vienen de dos renders.

**Las figuras se dibujan en macOS.** La fuente es Helvetica si está y DejaVu
Sans si no, así que un render en Linux cambia la tipografía. CI no dibuja.

**Una figura o tabla nueva** es un módulo en `src/gen/plots/` o
`src/gen/tables/` que declara sus `ARTIFACTS` y los dibuja en `render`, más una
línea en `src/gen/registry.py`. `gen check` falla si el documento no la incluye.

## El plugin de fugue

La campaña no vive en fugue: `src/fugue_thesis/` la agrega desde afuera con la
[API de plugins de fugue](https://github.com/joaquinarroyo/fugue#extending),
importando solo `fugue.api`. La dependencia va de este repo a fugue, nunca al
revés.

- `experiments.py` declara E01–E17 y la escalera de la ablación. Son datos: no
  importa fugue ni torch, así que `gen` lo lee sin tener fugue instalado.
- `plugin.py` registra en fugue esos experimentos, los modelos (`lenet`,
  `mobilenet_v3_small`, `transformer`, `xlm_roberta`, `vgg16_cbam`) y los
  datasets (`cal_housing`, `wikitext`, `sst2`, `imagenette`, `flowers102`) que
  fugue ya no trae. Los nombra por ruta de import, así que registrarlos no
  importa torch.
- fugue lo carga por el entry point `fugue.plugins` de `src/pyproject.toml`
  (`thesis = "fugue_thesis.plugin"`), o con `FUGUE_PLUGINS=fugue_thesis.plugin`.

El extra `fugue` instala la versión fijada (`fugue-bench==0.3.0`, de PyPI) y las
dependencias de esos modelos y datasets. Se sube a mano cuando el plugin
necesita algo nuevo de fugue.

```bash
cd src
uv sync --extra fugue
uv run fugue list                            # E01–E17 junto a los de fugue
uv run fugue run --exp E01 --exec seq mp     # medir: necesita una GPU NVIDIA
```

Las campañas están cerradas y sus resultados están en `src/data/`: dibujar y
compilar no necesitan fugue. En CI, el job `plugin` instala el extra con torch
para CPU y prueba el plugin contra el fugue fijado.

## Figuras en la página

Dos reglas, y las dos se verifican mirando el PDF compilado, no el `.tex`:

1. **Una figura va entre texto**, cerca de donde se la discute. Nunca sola en su
   página ni al final de una sección.
2. **Una figura no puede producir espacio en blanco.** El blanco sólo es
   aceptable después de texto: el final de un capítulo, o el verso que la clase
   `book` deja antes del siguiente.

Lo que las hace cumplir no es el especificador de posición ---probé `[!htb]` y
aflojar `topfraction`, `bottomfraction` y `textfraction`, y los huecos quedaron
idénticos al decimal--- sino dos cosas:

- **El bloque `figure` se declara antes de los párrafos que la discuten.** Así
  LaTeX la ubica arriba de la página siguiente y el texto fluye debajo;
  declarada después, queda como último elemento de la sección y
  `placeins[section]` la fuerza a una página propia, vaciando la anterior.
- **Un par apilado (a)/(b) a ancho de página no puede pasar de ~2.5 pulgadas
  por panel.** La caja de texto mide 9.5 y el par más su epígrafe se las come.

Para medirlo: rasterizar con `pdftoppm -r 50 -png` y buscar la corrida vertical
de filas blancas más larga dentro de la mancha. Por encima del 12 % hay que
mirar esa página.

## Tablas

El estándar sale de Püschel, *Small Guide to Making Nice Tables* (ETH/CMU), más
tres decisiones propias que la guía no cubre. Las diecisiete tablas del
documento lo cumplen; una tabla nueva se revisa contra esta lista.

De la guía:

1. **Sin líneas verticales**, nunca.
2. **Tres líneas horizontales y nada más**: `\toprule`, `\midrule` bajo el
   encabezado y `\bottomrule`. Los grupos dentro del cuerpo se separan con
   `\addlinespace`, no con otra línea.
3. **Sin líneas dobles.**
4. **Aire entre filas**: `\renewcommand{\arraystretch}{1.2}`. La excepción son
   las tablas de página completa ---la de HPO tiene cuarenta y ocho filas---,
   donde baja a 1.1 para que entren con su nota al pie.
5. **Sin espacio contra los bordes**: `@{}` a los dos lados del preámbulo de
   columnas.
6. **Alineación**: texto a la izquierda, números a la derecha, y sólo las
   columnas de símbolos al centro. Ante la duda, a la izquierda.
7. **Epígrafe arriba** ---al revés que las figuras---, con la unidad de medida
   en el encabezado de la columna cuando corresponde (`Tiempo (s)`, `U (%)`).

Propias:

8. **Todas las tablas ocupan la medida**, 16 cm. Ninguna se pasa ---la de HPO
   llegaba a 17,4 cm e invadía los márgenes--- y ninguna queda angosta y perdida
   en el centro. Cómo se llega depende de si la tabla resalta celdas:
   - **Sin resaltado**: `\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}} …
     @{}}`.
   - **Con celdas resaltadas** ---las que marcan el ganador con
     `\cellcolor`---: se llega subiendo `\tabcolsep`, nunca con
     `\extracolsep{\fill}`. El relleno elástico no lleva color, así que el
     resaltado sale cortado en tiras con huecos blancos en el medio;
     `\tabcolsep`, en cambio, queda pintado. El valor sale de la cuenta
     `tabcolsep = (16 cm − ancho del contenido) / (2·(columnas − 1))`.
   Si el contenido no entra a `\small`, primero se baja `\tabcolsep` y recién
   después el cuerpo a `\scriptsize`.
9. **El epígrafe es un título, no una leyenda.** Lo que glosa columnas,
   abreviaturas o cómo se lee la tabla va en una **nota al pie de la tabla**, en
   `\scriptsize` y al ancho de la tabla. Es lo que ya hacen las tablas que
   genera fugue.
10. **Toda tabla lleva número y se referencia en el texto.** Las que no pueden
    flotar ---porque completan la oración que las introduce o porque el rótulo
    no se debe separar del cuerpo--- se numeran igual con `\captionof{table}`
    dentro de un `minipage`, sin volverlas flotantes.

Las tablas de `document/src/table_*.tex` las genera `src/gen/tables/`, y los puntos 1--8
están aplicados en el generador: un cambio de formato se hace ahí y se promueve,
nunca a mano sobre el `.tex`, que `gen check` rechaza.

## Convenciones

### Idioma

- **El documento y esta documentación, en español.** Los `.tex`, el README y
  este archivo: es una tesina de la UNR y se defiende en español.
- **Todo lo demás, en inglés**: `setup.sh`, los comentarios de `.gitignore` y de
  los JSON de configuración, y cualquier código que aparezca. La regla es la
  misma en los cuatro repos del workspace, y la excepción son exactamente los
  `.tex` y los README que acompañan a un documento en español.

### Otras

- Conventional Commits, en español, explicando **por qué** y no qué.
- **Nunca agregar trailers de agente** — `Co-Authored-By: Claude`, `Generated
  with …`, links de sesión, o el equivalente de cualquier otro agente. El
  mensaje explica el cambio; quién lo tipeó no es parte del registro.
- `main` cambia solo por PR, con el CI en verde (lo exige el ruleset). Los PRs
  se mergean **siempre con rebase** (`gh pr merge --rebase`), nunca con merge
  commit ni squash: la historia de `main` queda lineal y cada commit conserva
  su mensaje.
- Plataformas: Linux y macOS. Windows no.
- Los intermedios de LaTeX están gitignoreados; `document/main.pdf` se versiona
  a propósito, para que leerlo no dependa de tener la toolchain.

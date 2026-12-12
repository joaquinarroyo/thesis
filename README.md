# Tesina de Grado

**Desarrollo de estrategias para el entrenamiento paralelo de modelos neuronales
en GPUs individuales**

[Licenciatura en Ciencias de la Computación](https://dcc.fceia.unr.edu.ar) —
Facultad de Ciencias Exactas, Ingeniería y Agrimensura, Universidad Nacional de
Rosario.

- Autor: Joaquín Arroyo
- Director: Dr. Matías Gerard · Codirector: Dr. Leandro Vignolo

Este repositorio contiene **el documento** y los generadores de sus figuras y
tablas. La herramienta experimental que produce los datos es
[fugue](https://github.com/joaquinarroyo/fugue), en un repo aparte; [chorus](https://github.com/joaquinarroyo/chorus) es la
librería que salió de acá, el ejecutor de modelo unificado hecho usable solo.

## Licencia

El documento está bajo [CC BY 4.0](LICENSE): se puede compartir y adaptar
citando la fuente. El código de fugue y de chorus va bajo MIT, en sus repos.

## Estructura

| Ruta | Qué hay |
| --- | --- |
| `paper/` | Fuente LaTeX. `main.tex` es la raíz; los capítulos y las tablas generadas están en `paper/src/`. |
| `figs/` | Figuras que compila el documento. Las escribe `gen promote` (ver abajo). |
| `gen/` | Generadores de las figuras y de las tablas con datos: `gen/plots/` y `gen/tables/`, un módulo por figura o por familia. |
| `preview/` | Lo que dibuja `gen preview`. No se versiona. |
| `docs/papers/` | Bibliografía en PDF. |
| `docs/examples/` | Tesinas de referencia, para formato y alcance. |
| `presentation/` | Presentación de la defensa. Vacía por ahora. |
| `paper/main.pdf` | **El documento compilado**, última versión. Es lo que se lee si no querés compilar nada. |
| `docs/proposal.pdf` | Propuesta de tesina presentada. |
| `docs/topic.pdf` | Definición del tópico. |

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

cd paper
tectonic --keep-intermediates main.tex               # conserva los auxiliares
tectonic main.tex                                    # -> paper/main.pdf
```

Son dos corridas porque, sin los auxiliares de una anterior, tectonic baja de
lugar un subíndice en una figura. El detalle está en [AGENTS.md](AGENTS.md).

Sin `--outdir`: el PDF versionado vive en `paper/`, al lado de sus fuentes, que
es donde tectonic lo deja. Mandarlo a otro lado deja una segunda copia que se
queda vieja sin que nada avise, y una lo hizo.

Resuelve la bibliografía y las referencias solo; no hace falta el
`pdflatex` → `bibtex` → `pdflatex` → `pdflatex` a mano. Con una TeX Live ya
instalada, `latexmk -pdf main.tex` desde `paper/` hace lo mismo.

La compilación emite warnings de fuentes (`rm-lmri9`, `zplmia`) y de
`\hbox` subllenos en la bibliografía. Son cosméticos y esperados.

`\graphicspath` apunta a `../figs/`, así que las imágenes se referencian por su
ruta dentro de esa carpeta: `\includegraphics{base_compile/speedup.png}`.

## Figuras y tablas

Las figuras y las tablas que requieren cálculo son derivadas de los resultados
de fugue. Se generan acá, con el paquete `gen/`, a partir de la copia de esos
resultados que vive en `data/` (de qué commit de fugue salió, en su README). Las
tablas informativas ---hardware, modelos, conjuntos de datos, la lista de
experimentos--- se escriben a mano en el `.tex`.

```sh
uv sync                       # una vez: el entorno de los generadores
uv run gen preview            # dibuja todo en preview/, sin tocar lo oficial
uv run gen preview plots.speedup        # o un generador, o una figura sola
uv run gen promote            # copia lo previsualizado a figs/ y paper/src/
uv run gen check              # lo oficial es lo que se promovió, de un solo render
```

`preview/` es para mirar: no se versiona, y cada `preview` dice qué cambió
contra la copia oficial. `promote` registra en `gen/promoted.json` el hash de
cada archivo y de los resultados de los que salió, y se niega a dejar copias
oficiales de dos renders distintos: mezclar renders es cómo el documento
termina citando números de una corrida y mostrando gráficos de otra.

Una figura o tabla nueva es un módulo en `gen/plots/` o `gen/tables/` que
declara sus `ARTIFACTS` y los dibuja en `render`, más una línea en
`gen/registry.py`. `gen check` falla si el documento no la incluye.

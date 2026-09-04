# Tesina de Grado

**Desarrollo de estrategias para el entrenamiento paralelo de modelos neuronales
en GPUs individuales**

[Licenciatura en Ciencias de la Computación](https://dcc.fceia.unr.edu.ar) —
Facultad de Ciencias Exactas, Ingeniería y Agrimensura, Universidad Nacional de
Rosario.

- Autor: Joaquín Arroyo
- Director: Dr. Matías Gerard · Codirector: Dr. Leandro Vignolo

Este repositorio contiene **el documento**. La herramienta experimental que
produce los datos y las figuras es [fugue](https://github.com/joaquinarroyo/fugue),
en un repo aparte; [chorus](https://github.com/joaquinarroyo/chorus) es la
librería que salió de acá, el ejecutor de modelo unificado hecho usable solo.

## Licencia

El documento está bajo [CC BY 4.0](LICENSE): se puede compartir y adaptar
citando la fuente. El código de fugue y de chorus va bajo MIT, en sus repos.

## Estructura

| Ruta | Qué hay |
| --- | --- |
| `paper/` | Fuente LaTeX. `main.tex` es la raíz; los capítulos y las tablas generadas están en `paper/src/`. |
| `figs/` | Figuras que compila el documento. Se sincronizan a mano desde fugue (ver abajo). |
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

cd paper && tectonic -X compile main.tex             # -> paper/main.pdf
```

Sin `--outdir`: el PDF versionado vive en `paper/`, al lado de sus fuentes, que
es donde tectonic lo deja. Mandarlo a otro lado deja una segunda copia que se
queda vieja sin que nada avise, y una lo hizo.

Resuelve la bibliografía y las pasadas necesarias solo; no hace falta el
`pdflatex` → `bibtex` → `pdflatex` → `pdflatex` a mano. Con una TeX Live ya
instalada, `latexmk -pdf main.tex` desde `paper/` hace lo mismo.

La compilación emite warnings de fuentes (`rm-lmri9`, `zplmia`) y de
`\hbox` subllenos en la bibliografía. Son cosméticos y esperados.

`\graphicspath` apunta a `../figs/`, así que las imágenes se referencian por su
ruta dentro de esa carpeta: `\includegraphics{base_compile/speedup.png}`.

## Figuras

Las figuras son derivadas: las genera fugue a partir de los CSV de las corridas
(`fugue plots`), que escribe un render con timestamp. **La copia a `figs/` es
manual** — se elige el render que corresponde y se copia acá, respetando la
estructura de subdirectorios (`base_compile/`, `hpo_nocompile/`, `ablation/`,
etc.). Lo mismo con las tablas generadas, que van a `paper/src/table_*.tex`.

Copiar el conjunto entero de un mismo render, no figuras sueltas de renders
distintos: mezclar renders es cómo el documento termina citando números de una
corrida y mostrando gráficos de otra.

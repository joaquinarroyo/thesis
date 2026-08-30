# Tesina de Grado

**Desarrollo de estrategias para el entrenamiento paralelo de modelos neuronales
en GPUs individuales**

Licenciatura en Ciencias de la Computación — Facultad de Ciencias Exactas,
Ingeniería y Agrimensura, Universidad Nacional de Rosario.

- Autor: Joaquín Arroyo
- Director: Dr. Matías Gerard · Codirector: Dr. Leandro Vignolo

Este repositorio contiene **el documento**. La herramienta experimental que
produce los datos y las figuras es [fugue](https://github.com/joaquinarroyo/fugue),
en un repo aparte; [chorus](https://github.com/joaquinarroyo/chorus) es la
librería que salió de acá, el ejecutor de modelo unificado hecho usable solo.

## Licencia

El documento está bajo [CC BY 4.0](LICENSE): se puede compartir y adaptar
citando la fuente. El código de fugue y de chorus va con licencia propia (MIT),
en sus repos. Ambos repos son privados por ahora.

## Estructura

| Ruta | Qué hay |
| --- | --- |
| `src/` | Fuente LaTeX. `main.tex` es la raíz; los capítulos y las tablas generadas están en `src/src/`. |
| `figs/` | Figuras que compila el documento. Se sincronizan a mano desde fugue (ver abajo). |
| `papers/` | Bibliografía en PDF. |
| `examples/` | Tesinas de referencia, para formato y alcance. |
| `slides/` | Presentación de la defensa. Vacía por ahora. |
| `main.pdf` | **El documento compilado**, última versión. Es lo que se lee si no querés compilar nada. |
| `proposal.pdf` | Propuesta de tesina presentada. |
| `topic.pdf` | Definición del tópico. |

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

cd src && tectonic -X compile main.tex --outdir ..   # -> main.pdf en la raíz
```

`--outdir ..` no es opcional: el PDF versionado vive en la raíz, no dentro de
`src/`. Sin eso queda una segunda copia en `src/main.pdf` y la de la raíz se
queda vieja sin que nada avise.

Resuelve la bibliografía y las pasadas necesarias solo; no hace falta el
`pdflatex` → `bibtex` → `pdflatex` → `pdflatex` a mano. Con una TeX Live ya
instalada, `latexmk -pdf main.tex` desde `src/` hace lo mismo.

La compilación emite warnings de fuentes (`rm-lmri9`, `zplmia`) y de
`\hbox` subllenos en la bibliografía. Son cosméticos y esperados.

`\graphicspath` apunta a `../figs/`, así que las imágenes se referencian por su
ruta dentro de esa carpeta: `\includegraphics{base_compile/speedup.png}`.

## Figuras

Las figuras son derivadas: las genera fugue a partir de los CSV de las corridas
(`fugue plots`), que escribe un render con timestamp. **La copia a `figs/` es
manual** — se elige el render que corresponde y se copia acá, respetando la
estructura de subdirectorios (`base_compile/`, `hpo_nocompile/`, `ablation/`,
etc.). Lo mismo con las tablas generadas, que van a `src/src/table_*.tex`.

Copiar el conjunto entero de un mismo render, no figuras sueltas de renders
distintos: mezclar renders es cómo el documento termina citando números de una
corrida y mostrando gráficos de otra.

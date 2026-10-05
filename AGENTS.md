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

**Acá no hay código de la herramienta.** Esto es LaTeX, figuras y bibliografía.
La herramienta experimental es [fugue](https://github.com/joaquinarroyo/fugue) y
la librería que salió de la tesina es
[chorus](https://github.com/joaquinarroyo/chorus), cada una en su repo.

## Estado

Escritura y revisión. Las campañas de benchmark están cerradas: el trabajo es
analizar resultados acumulados y escribir, no lanzar experimentos nuevos.

## Layout

| Ruta | Qué hay |
| --- | --- |
| `paper/main.tex` | Raíz del documento. Ordena los capítulos con `\input`. |
| `paper/src/` | Capítulos, y las tablas generadas (`table_*.tex`). |
| `paper/preamble.tex`, `math_preamble.tex`, `settings.tex` | Preámbulo y estilo. |
| `paper/tesina.bib` | Bibliografía. |
| `paper/main.pdf` | El compilado, al lado de sus fuentes. |
| `figs/` | Figuras que compila el documento. |
| `docs/papers/` | Bibliografía en PDF. |
| `docs/examples/` | Tesinas de referencia, para formato y alcance. |
| `presentation/` | Presentación de la defensa. Vacía por ahora. |

## Comandos

```bash
./setup.sh    # instala tectonic si falta, y compila

# A mano:
cd paper && tectonic -X compile main.tex
```

Sin `--outdir`: el PDF versionado vive en `paper/`, que es donde tectonic lo
deja. Mandarlo a otro lado deja una segunda copia que se queda vieja sin que
nada avise, y una lo hizo —durante dos días la raíz tuvo un build anterior a
las figuras que decía mostrar.

`\graphicspath` apunta a `../figs/`, así que las imágenes se referencian por su
ruta dentro de esa carpeta: `\includegraphics{base_compile/speedup.png}`, sin
prefijo.

## Figuras y tablas: se copian a mano

Son derivadas. Las genera fugue (`fugue plots`) a partir de los CSV maestros de
las corridas, en un render con timestamp. De ahí **se copian a mano**: imágenes
a `figs/`, respetando los subdirectorios (`base_compile/`, `hpo_nocompile/`,
`ablation/`), y las tablas generadas a `paper/src/table_*.tex`.

No hay automatización, y es deliberado. Hubo un script y se eliminó: importaba
`helpers.paths` de fugue por `sys.path`, atando este repo al otro. El riesgo
real tampoco es la copia sino **mezclar renders**: figuras de una corrida con
números citados de otra. Eso se evita copiando un render entero de una vez, que
es una disciplina, no algo que un script imponga.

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

Las diez tablas de `src/table_*.tex` las genera fugue y se copian a mano: los
puntos 1--8 están aplicados también ahí, así que **una copia nueva desde un
render los pisa** y hay que volver a aplicarlos ---o arreglarlo del lado de
fugue, que es donde corresponde---.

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
- Plataformas: Linux y macOS. Windows no.
- Los intermedios de LaTeX están gitignoreados; `paper/main.pdf` se versiona
  a propósito, para que leerlo no dependa de tener la toolchain.

## Skills disponibles

En `.claude/skills/`, porque codifican algo de *este* repo:

| Skill | Para qué |
| --- | --- |
| `research` | Buscar papers, trabajo relacionado, estado del arte. Chequea `docs/papers/` primero. |
| `pdf-annotations` | Leer anotaciones hechas sobre `paper/main.pdf` en Preview/Skim/PDF Expert y volcarlas a los `.tex`. |

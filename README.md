# Tesina de Grado

**Desarrollo de estrategias para el entrenamiento paralelo de modelos neuronales
en GPUs individuales**

[Licenciatura en Ciencias de la Computación](https://dcc.fceia.unr.edu.ar) —
Facultad de Ciencias Exactas, Ingeniería y Agrimensura, Universidad Nacional de
Rosario.

- Autor: Joaquín Arroyo
- Director: Dr. Matías Gerard · Codirector: Dr. Leandro Vignolo

**El documento:** [`document/main.pdf`](document/main.pdf), la última versión
compilada.

## De qué trata

Buena parte de la experimentación con aprendizaje automático consiste en muchos
entrenamientos independientes —ensambles, validación cruzada, búsquedas de
hiperparámetros— que, cada uno por separado, no saturan la GPU. Ejecutados uno
detrás de otro, dejan cómputo y memoria ociosos.

La tesina estudia de manera sistemática y reproducible tres estrategias para
entrenarlos a la vez sobre una única GPU, contra un *baseline* secuencial que
ejecuta los mismos trabajos uno a continuación del otro:

- **CUDA MPS**, el componente del *driver* de NVIDIA que deja que varios
  procesos ejecuten *kernels* de forma simultánea.
- **Ray**, que reparte los trabajos entre procesos desde una capa de
  planificación de recursos.
- **El Modelo Unificado**, una implementación propia del enfoque de UnifiedNN
  (cuyos autores no publicaron el código): fusiona los modelos en un único
  proceso y, cuando comparten arquitectura, ejecuta cada operación una sola vez
  para todos.

La comparación cubre quince experimentos en una NVIDIA T4, con y sin compilación
del modelo, más dos cargas heterogéneas en una L4, y mide tiempo, *throughput*,
energía, memoria pico, utilización de GPU y la calidad de cada entrenamiento.
Ninguna estrategia gana en todo: el resultado central es un compromiso entre
tiempo, energía y memoria, y el trabajo termina caracterizando en qué tipo de
carga y con qué recurso escaso se destaca cada una. El resumen completo está al
principio del documento.

## fugue, la herramienta de la tesina

Para medir se diseñó y desarrolló [fugue](https://github.com/joaquinarroyo/fugue),
un *benchmark* que ejecuta los mismos trabajos con cada estrategia y registra
las métricas de cada grupo y de cada entrenamiento. Se publica por separado
(en PyPI, como `fugue-bench`) y es independiente de la tesis: sirve para
cualquier modelo o dataset.

La tesis lo usa **como plugin**. [`src/fugue_thesis/`](src/fugue_thesis/) agrega
a fugue, desde afuera, lo que la campaña necesita: los diecisiete experimentos
(E01–E17), sus modelos y sus datasets. fugue no sabe nada de la tesis; la
dependencia va en un solo sentido. Los resultados de esa campaña están en
[`src/data/`](src/data/), con la descripción de cómo se midieron.

## Qué hay en el repo

| Ruta | Qué hay |
| --- | --- |
| `document/` | El documento: fuente LaTeX y `main.pdf`. |
| `src/` | El código: el plugin de fugue, los resultados de la campaña y los generadores de las figuras y tablas del documento. |
| `references/` | Bibliografía en PDF, la propuesta de tesina y la definición del tópico. |
| `presentation/` | La presentación de la defensa. Vacía por ahora. |

Cómo compilar el documento, instalar el código y regenerar las figuras está en
[`AGENTS.md`](AGENTS.md).

## Licencia

El documento está bajo [CC BY 4.0](LICENSE): se puede compartir y adaptar
citando la fuente. El código de fugue va bajo MIT, en su repo.

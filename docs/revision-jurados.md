# Revisión de la tesina — checklist maestro

Diez revisiones independientes sobre `paper/main.pdf` (110 pp., build del
2026-09-08), una por tramo, sin comunicación entre ellas. **172 objeciones: 21
bloqueantes, 84 mayores, 67 menores.**

Los informes completos de cada jurado están al final de este archivo, en el
mismo orden.

---

## Estado al cerrar la rama `fix/revision-jurados`

⚠️ **Las casillas de los checklists de abajo son el estado del análisis, no el
de la ejecución.** Se dejan como están porque su valor es el registro de qué se
decidió y por qué ---sobre todo de los descartes, que es lo que no se puede
reconstruir mirando el `.tex`---. Lo que efectivamente se bajó está en el
historial de la rama, un commit por archivo o por familia.

### Cerrado

- **Los siete arreglos de código.** `F1` a `F5` y `F7` en `fugue`, `F7` en
  `chorus`, `F2` en `fugue`. Tres cambian números publicados: la fila FIFO de
  las tablas resumen, la dispersión de las tablas de tiempo, y la banda de
  significancia de las figuras de calidad, que baja las celdas detectables de 5
  a 3 sin compilar y de 9 a 1 compilando.
- **`S1`**, el sondeo del tope de MPS. Única corrida nueva. Datos en
  `docs/s1/`.
- **La bajada al documento**, archivo por archivo: capítulos 2, 3, 4, 5, 6, el
  apéndice, el resumen, la introducción y la estructura anunciada.
- **La maquetación**, verificada sobre el PDF: ningún flotante abre ni cierra
  una sección, los 44 quedan a menos de una página de alguna referencia suya, y
  los parámetros de colocación quedan en un solo lugar. Más los índices de
  figuras y tablas.
- **El capítulo de disponibilidad** (`T1.1`), reescrito: `fugue` como banco,
  `chorus` como la biblioteca que salió de la estrategia, y las líneas futuras
  conectadas a ella.

### Bloqueado por falta de la fuente primaria

Ocho objeciones sobre citas, todas de la forma «esta cita no dice lo que se le
atribuye»: `J02-12`, `J02-13`, `J02-14`, `J02-15`, `J02-17`, `J05-13`,
`J05-15`, `J10-O11`. No se tocaron porque escribir una cifra sin verificarla es
el error que los jurados marcaron, y **dos veces el jurado tuvo la cifra mal**
---Salus y HFTA---.

### Resuelto sin correr, con la salida decidida y bajada

Las seis objeciones marcadas **⚠️ VOS·corrida** se resolvieron una por una en
**R27** (2026-09-10) y las seis salidas están en el documento. **Ninguna quedó
como pendiente abierto**: cada una tiene escrito qué se dice en lugar de la
medición que no se hizo.

| | qué se decidió | dónde quedó |
| --- | --- | --- |
| ⚡ `S1` · tope de MPS | **se mide**, con umbral de $3\sigma$ declarado antes de correr | §4.3 y el cap. 6; datos en `docs/s1/` |
| `J04-6` · *overhead* de Ray | se declara con su **procedencia real**: es un margen adoptado tras un OOM empírico, y la documentación de Ray no publica valor por actor contra el cual citarlo | §4.6 |
| `J08-2` · costo de compilar | ⚠️ **la objeción se debilitó al verificarla**: §5.8 sí mide —regresa el cociente contra la duración y lee el punto de equilibrio del desplazamiento vertical—. Quedaba una palabra: llamaba «tamaño del costo fijo» a lo que es el punto de equilibrio. Se agrega además la cota inferior que el banco sí da, +106 s en E07 | §5.8 |
| `J08-12` · *streams* en E16 | se presenta como **hipótesis compatible con las cifras** y no como mecanismo medido, con la candidata alternativa —la variedad de arquitecturas— nombrada, y queda como línea de estudio | §5.9 |
| `J08-13` · vmap × compile | **no se declara nada, y el razonamiento cierra**: una vez que `J08-4` corrige §5.9 a aporte marginal, el texto no afirma nada sobre compilar sin vectorizar. Sin sobreafirmación no hace falta salvedad | --- |
| `J04-5` · Ray sobre MPS | el autor tenía razón —son comparaciones independientes, no incrementales— pero había **una** oración que sí atribuía al mecanismo. Cubierta por `J06-9` | §5.3 |

### Lo que queda sin medir, y qué dice el texto en su lugar

Cuatro mediciones, todas con su salvedad escrita donde corresponde, de modo que
**el documento no sobreafirma en ningún caso**:

| | el texto dice | lo que falta |
| --- | --- | --- |
| `J04-4`·`J06-10` | el sondeo de tres experimentos no detectó diferencia, **con su $n=1$ dicho**: descarta un efecto grande, no uno chico | el barrido completo, 9 corridas |
| `J07-12` | los dos sesgos del pico están declarados ---muestreado y de dispositivo entero--- y el contraste se nombra como pendiente | contraste contra el contador por proceso |
| `J07-4` | §5.7 remite a la observación del apéndice: la pérdida de diversidad **sólo puede ser adversa**, y ninguna medición del cap. 5 es sensible a ella | exactitud del comité agregado; exige reentrenar los seis ensambles |
| `J03-O15` | §3.7 remite a §4.3, que da el valor del tope y el resultado del sondeo | la semántica del tope: dos clientes al 50 %, uno ocioso |

Si aparece GPU, la más barata y la que más cierra es cronometrar la primera
iteración por estrategia: daría el costo de compilación en segundos, que hoy
sólo está acotado por diferencia.

### Diferido

- **`J02-18`** ---resuelto parcialmente y por decisión (2026-09-12)---. Se
  agrega la referencia al \emph{ensembling} por `vmap` de la documentación de
  PyTorch, porque **usa las mismas tres primitivas** que el Modelo Unificado
  (`stack_module_state` + `functional_call` + `vmap`) y no citarla dejaba un
  flanco de atribución. Lo decisivo, verificado en la fuente: su \emph{benchmark}
  es `Predictions without vmap` / `Predictions with vmap`, o sea **inferencia
  sobre un ensamble ya entrenado**, sin \emph{backward} ni optimizador. Eso
  convierte la cita en defensa: la primitiva está documentada, y lo está para el
  caso donde no existe nada de lo que el Apéndice A demuestra.
  **Se desestiman AntMan, Gandiva y la tabla comparativa de cierre.** Ninguno es
  nuevo ---Gandiva es OSDI'18 y AntMan OSDI'20, los dos anteriores a Salus, Zico,
  MISO y UnifiedNN, y con Wencong Xiao como primer autor de ambos y coautor de
  Zico---. **Gandiva** es de nivel de clúster: hace \emph{time-slicing} y
  migración entre nodos, un nivel por encima de todo lo que la tesina compara.
  **AntMan** sí es compartición de una GPU con escalado dinámico dentro del
  \emph{framework}, pero no compite con ninguna estrategia evaluada, no cambia
  ninguna afirmación del documento y es un tercer ejemplar de la categoría que
  Salus y Zico ya representan; lo único propio que aportaría ---estar desplegado
  en producción a escala--- lo cubre mejor el relevamiento de telemetría de la
  motivación, que da utilización medida. ⚠️ Corrección de mi propio análisis:
  llegué a recomendar AntMan por tener «el mecanismo más cercano», que no es lo
  mismo que cambiar algo.
- **`T1.2`** ---agradecimientos---, lo escribe el autor.
- El renombre del estimador se hizo **sólo en el documento**; el repositorio
  conserva el nombre anterior porque cambiarlo rompe la columna de los CSV ya
  registrados.

### Hallazgos que ningún jurado vio

1. **El modo de `torch.compile` difiere por estrategia** (`N1`). Sólo el Modelo
   Unificado captura el paso en un grafo, porque es el único que impone la forma
   de lote constante que la captura exige. El 5,8× del titular no está
   contaminado ---es sin compilar contra sin compilar--- pero los puntos de
   equilibrio sí lo estaban sin declararlo.
2. **El reparto asimétrico de procesos de carga** (`N4`), que acompaña al ahorro
   del *pipeline* compartido cada vez que aparece.
3. **Las corridas se ejecutaron por bloques de estrategia**, lo que confunde
   estrategia con bloque temporal.
4. **Dieciocho corridas sobre un anfitrión 10 % más rápido**: las tres
   repeticiones de la configuración compilada del Modelo Unificado en los seis
   ensambles. El sesgo favorece a la rama compilada y en E05 y E06 compilar
   pierde igual, así que las conclusiones se sostienen *a pesar* del sesgo ---pero
   §5.1 afirmaba que las diferencias de reloj se limitaban a la otra instancia.
5. **La banda de significancia degeneraba en dos experimentos** ($\sigma = 0$
   entre repeticiones), con lo que cualquier desviación disparaba.

### Premisas del jurado que resultaron falsas

Tres, verificadas contra la fuente: el compartir caché de Inductor de `J04-1`,
el signo de las detecciones de `J07-3`, y la inverificabilidad de `J08-1`. Y dos
correcciones propuestas por jurados eran a su vez incorrectas: el título de
Salus y las cifras de HFTA. **Ninguna se aplicó.**

## Cómo se usa

**Las casillas viven solo en este checklist**, no en los informes de abajo. Un
punto, un lugar donde tildarlo: si estuviera en los dos, se desincronizan.

Cuatro estados:

| | Significa |
| --- | --- |
| `[ ]` | Abierto. Nadie lo miró todavía. |
| `[>]` | **Resuelto en decisión, falta la bajada al `.tex`.** El qué está cerrado y escrito en su `R<n>`; lo que falta es escribirlo en el capítulo. |
| `[x]` | Bajado al `.tex` y verificado. |
| `[~]` | Descartado o diferido, **con la razón escrita abajo**. Un jurado se equivoca como cualquiera; lo que no se puede es que el descarte no quede registrado. |

El ID (`J04-2`) apunta al informe del jurado 4, objeción 2 — ahí está la cita
textual, la página y la corrección propuesta. El ID `R<n>` apunta a
[Resoluciones](#resoluciones), donde está lo que decidimos y qué texto va dónde.
Los `N<n>` son hallazgos nuestros, que ningún jurado vio. Los `F<n>` son
arreglos de código en `fugue`, que van en su propia sección al final y **se
aplican todos juntos**.

Un punto marcado **⛓️ `F<n>`** está bloqueado: cita números que van a cambiar
cuando se regeneren figuras y tablas, así que no se puede bajar antes. Los que
no lo llevan no esperan a nada.

### Protocolo: un punto por vez, contra la fuente primaria

**Decisión (2026-09-09).** `AUTO` responde *"¿necesito un insumo del autor?"*,
**no** *"¿es seguro aplicarlo sin mirar?"*. Presentar los dos ejes juntos induce
a confiar de más, y ya pasó: `J05-3` estaba clasificado `AUTO` y resolverlo sin
preguntar habría escrito «el modo es `reduce-overhead`» en §4.5 sin descubrir
que **el modo difiere por estrategia** (`N1`). Lo destrabó una pregunta del
autor, no la clasificación.

Por eso: **no se resuelve ningún punto en tanda.** Uno por vez, y cada uno pasa
por los cinco pasos:

1. **Qué afirmó el jurado**, con su cita y su página.
2. **Verificar contra la fuente primaria** — el `.tex`, el código de `fugue`,
   los CSV. **Nunca dar por buena la premisa del jurado**: leyeron el PDF, no el
   repo.
3. **Qué resultó cierto, qué falso, qué cambió de diagnóstico.**
4. **Proponer la bajada, concreta**: qué cambia, en qué archivo y en qué
   sección. Va a la tabla [Qué cambia, concretamente](#qué-cambia-concretamente),
   respetando sus dos reglas — **reemplazar antes que agregar**, y **nivel de
   mecanismo, no de API**. **Un punto sin fila en esa tabla no puede pasar a
   `[>]`.**
5. **Frenar.** La decisión de bajarlo es del autor.

El paso 2 es el que paga. Toda objeción que diga *"el documento no declara X"*
obliga a ir a buscar qué es X, y ahí es donde aparecen los hallazgos propios.

### R3 — El nudo de energía en HPO: dos preguntas, dos métricas

**Estado**: analizado. `J03-O1` listo para bajar; el resto necesita decisión.
**Toca**: `J03-O1`, `J07-9`, `J07-10`, `N2`, `N3`.

#### El punto de partida

`total_samples` son las muestras **realmente procesadas**, no las que se
habrían procesado. Se ve en E14: FIFO 3 200 000 (seis configuraciones
completas) contra ASHA 2 533 333 — el número fraccionario delata *trials*
cortados a mitad.

Entonces con poda `samples` baja **y la energía baja con él**. Por eso
`samples/J` no se rompe: es una tasa, los dos términos escalan juntos.

#### Las dos preguntas, que no son la misma

| Pregunta | Métrica | Rol en HPO |
| --- | --- | --- |
| ¿Cuánta energía por muestra? | `samples/J` | **Diagnóstico** del mecanismo. Aísla la estrategia de concurrencia de la poda. |
| ¿Cuánta energía cuesta completar la búsqueda? | energía cruda | **Criterio de selección** — pero hay que cruzarlo con la calidad hallada, porque las búsquedas no son equivalentes. |

Precisamente **porque** normaliza la poda, `samples/J` no puede ser el criterio
de selección en HPO: diría que ASHA y FIFO empatan, y escondería lo único que
importa ahí — que ASHA terminó con 31 % menos energía. Es lo que `J07-9` ya
había resuelto bien.

#### Dispersión real de `samples/J` (Ray, sin compilar, media de 3)

| | rango s/J | dispersión |
| --- | --- | --- |
| E12 | 93,9 – 100,4 | 6,9 % |
| E13 | 25,6 – 26,6 | 4,1 % |
| E14 | 164,1 – 183,2 | 11,6 % |
| E15 | 62,8 – 73,4 | **16,7 %** |

⚠️ **Corrección de una afirmación previa mía**: llegué a escribir que `samples/J`
era «casi invariante al planificador, 4 % en el peor caso». **Es falso** — salió
de comparar sólo `asha` contra `fifo` y dejar `hyperband` afuera. Con las cuatro
filas la dispersión llega a 16,7 %.

#### Verificado y correcto: §5.4 y la tabla integral

- `experiments.tex:681-708` da a HPO lectura aparte, con tabla propia, y
  descuenta la poda explícitamente. Sus dos números reproducen contra el CSV:
  «96.7 de Ray con ASHA» en E12 → calculo **96,75** ✓; «21 % menos de muestras»
  en E14 → **20,8 %** ✓.
- `summaries.py:299-303`: la tabla integral lleva **dos filas de Ray a
  propósito** (`ray:fifo`, `ray:best`) con el argumento correcto escrito en el
  comentario.

#### El defecto: `summaries.py:175-187`

`_one_scheduler()` elige, por experimento, **el planificador con menor
$T_{group}$**, y después reporta la métrica que la tabla pida. En las tablas
resumen (5.6, 5.7, 5.8) eso significa **seleccionar por tiempo y reportar
energía**: dos variables distintas.

Como el más rápido en los cuatro HPO es siempre uno que poda, el **0,62
resaltado como mejor** en la columna HPO de la Tabla 5.6 mide, en buena parte,
«gastó menos porque hizo menos».

Es `J07-10`, más preciso que como lo formuló el jurado: no es que agregue el
planificador que poda, es que **el criterio de selección no es el de la métrica
reportada**.

---

### R4 — $k^*$ y `num_workers`: el confundido no era el que se creía

**Estado**: verificado contra los 504 grupos.
**Baja de gravedad**: `J04-3`, `J06-1`, `J04-2`, `X1`. **Abre**: `N4`.

#### El $k^*$: el problema es casi inexistente

Cuatro jurados marcaron que $k^*$ no se reporta y temieron que MPS y Ray no
corrieran los $K$ trabajos juntos. Sobre `master_groups.csv`:

**`max_parallel < K` en 2 filas de 414.** Las dos son E06/Ray compilado, que
corrió a 13 y 14 en dos de sus tres repeticiones en vez de 15.

En 412 de 414, **la concurrencia efectiva es exactamente $K$**. El eje de la
Figura 5.2 mide lo que dice, y la comparación no está confundida por grados de
concurrencia distintos. La objeción se reduce a **declararlo**, que era la mitad
menor de lo que pedían.

Las dos excepciones sí hay que decirlas: caen en E06, la celda del titular, y
hacen que el número de Ray compilado ahí sea **levemente pesimista**.

#### `num_workers`: acá sí hay una asimetría, y es estructural

`num_workers` es **por unidad** (`base.py:79`). El host tiene **8 núcleos**
(`cpu_cores`, constante en todo el banco). Reparto verificado:

| exp | seq | mp | ray | unificado |
| --- | --- | --- | --- | --- |
| E01 | 8 | 8 | 8 | 8 |
| E02 | 8 | 3 | 3 | 8 |
| E04, E05, E09–E11 | 8 | 5 | 5 | 8 |
| E12, E13 | 8 | 4 | 4 | 8 |
| E14 | 8 | 3 | 3 | 8 |
| E15 | 8 | 2 | 0–2 | 8 |
| **E06** | 8 | **1** | **0–1** | 8 |

Lo que eso significa en E06 ($K=15$):

- **seq**: 1 unidad × 8 *workers*, un solo *loader*.
- **unificado**: 1 unidad × 8 *workers*, **un solo *loader* compartido** que
  alimenta a los 15 sub-modelos.
- **mp**: 15 unidades × 1 *worker* = **15 procesos de carga sobre 8 núcleos**, y
  **15 *pipelines* independientes**, cada uno decodificando y aumentando por su
  cuenta.
- **ray**: ídem, y con 0 *workers* en algunas corridas — carga en el proceso
  principal.

El total de *workers* es comparable; **la estructura no**. Un *pipeline*
compartido contra quince, con el host sobresuscrito en el segundo caso.

#### Consecuencias

1. **`J04-2` pierde su pedido principal.** El jurado quería una corrida de
   control «secuencial con $w$ máximo» sospechando que el *baseline* estaba
   sub-configurado. **Ya corre con $w$ máximo**: 8 *workers*, los 8 núcleos del
   host, en los quince experimentos. La corrida es **moot** y el punto sale de
   `⚠️ VOS·corrida`. Si el secuencial igual queda limitado por la entrada al
   49,8 % de utilización, eso es propiedad de la carga y no de la
   configuración — que es una posición defendible y hoy no está escrita.
2. **`J04-3`, `J06-1` y `X1` bajan de bloqueante a mayor**: es un problema de
   divulgación, no de validez.
3. **Aparece `N4`**, que es el confundido real.

#### Las 2 filas de E06/Ray: no se desestiman, son el overhead

Pregunta del autor: ¿esas filas hay que descartarlas, o son justamente el
límite del overhead de Ray? **Lo segundo, y está explícito en el código.**

`ray.py:130-170` estima en **dos pasadas**:

1. Estima los *jobs* que entran contando sólo el *head* de Ray.
2. `total_overhead_mb = head_overhead_mb + jobs × _RAY_WORKER_OVERHEAD_MB`
3. Re-optimiza con el overhead completo, capado en $K$.

Con $K=15$: $400 + 15\times150 = 2650$ MB de RAM que se descuentan **antes** de
que entre un solo trabajo. Eso es lo que empuja a 13–14. **No es ruido: es el
mecanismo que la tesina declara como el límite definitorio de Ray, apareciendo
en los datos.**

#### De dónde salen las dos constantes: una se mide, la otra no

**El *head* se mide en vivo, por corrida.** `ray.py:492-499` lee
`/proc/meminfo` antes y después de `ray.init()` y toma la diferencia:

```python
_measured_head_mb = max(50.0, _ram_before_mb - _ram_after_mb)
```

Si no puede leerlo, **aborta** («head overhead cannot be measured»). El
`head_overhead_mb: float = 400.0` de `ray.py:112` es **sólo el default de la
firma**, que el camino de producción nunca usa — queda para el simulador
(`sim_layouts.py:127-128`).

**El overhead por actor sí es una constante sin procedencia**:
`_RAY_WORKER_OVERHEAD_MB = 150` (`ray.py:55`).

Búsqueda agotada, sin resultado. **No sale de bibliografía y no hay rastro de
que se haya medido**:

- **Historial.** Nació en `641e9edf` (11-mar-2026) junto a otras dos:
  `_RAY_HEAD_OVERHEAD_MB = 400` y `_TUNE_HEAD_OVERHEAD_MB = 700`. El commit las
  llama *«estimates»* — lo más cerca de una procedencia que hay, y apunta a
  asumidas. Tres números redondos.
- **Y las otras dos fueron reemplazadas después** por la medición en vivo de
  `/proc/meminfo`. Ésta no. El repo evolucionó hacia medir el *head* y dejó el
  término por actor atrás.
- **Hay una nota honesta, pero sólo para el *head*** —
  `sim_layouts.py:47-49`: *«The executor measures it at runtime; here it is an
  assumption, so it is a flag.»* El 150 no tiene ni ese comentario ni ese flag.
- **Descartado el resto**: `fugue` no tiene `docs/`; `AGENTS.md:491` describe el
  mecanismo de dos pasadas pero no su origen; `profile_resources.py` perfila
  VRAM/RAM del modelo, no de Ray; ningún commit del historial menciona medir
  overhead de actores.

⚠️ **Lectura no verificada**: 150 MB es plausible como costo *marginal* de
infraestructura Ray por actor, si el `ram_mb` por trabajo ya cubre el proceso de
entrenamiento con PyTorch adentro. Es razonamiento, no dato. Si el real fuera el
doble, `max_parallel` en E06 bajaría bastante más que a 13.

⚠️ **Y lo medido no se guarda.** `_measured_head_mb` es una variable local: no
va al CSV, no se loguea, no queda en ningún artefacto. Se mide, se usa y se
tira.

#### Qué queda por validar, y cómo

Sólo el **150 MB por actor**. Tres caminos, de menor a mayor costo:

1. **Anotarlo y declararlo** en §4.4: el reparto de Ray descuenta un *head*
   medido en vivo más 150 MB por actor asumidos. Es honesto y cuesta una
   oración. **Mínimo aceptable.**
2. **Buscar en la documentación de Ray / Ray Tune** un valor de referencia para
   el consumo de un actor ocioso, y citarlo. Si coincide con el orden de
   magnitud, la constante deja de ser arbitraria.
3. **Validarlo empíricamente** — que es lo que pedía `J04-6`: RSS del
   coordinador y de los actores con `psutil` durante una corrida. Cierra las dos
   cosas de una, y de paso permitiría **persistir `_measured_head_mb` al CSV**,
   que hoy se descarta.

#### Consecuencia para `J04-6`

El jurado dijo que el overhead «nunca se mide». **Es parcialmente falso**: el
*head* sí, en vivo y con fallo duro si no puede. Lo que no se mide es el término
por actor, y **ése es el que escala con $K$** — con $K=15$ son 2250 de los
~2650 MB descontados. O sea: la parte medida es la chica, y la asumida es la que
manda en las celdas grandes.

Las 2 filas de E06 siguen sin desestimarse: son el presupuesto volviéndose
vinculante. Pero **no son evidencia independiente del overhead real de Ray**,
porque el término dominante salió de una constante.

#### Hallazgo lateral: la caché de Inductor en disco es sólo para MPS y Ray

`TORCHINDUCTOR_FX_GRAPH_CACHE=1` y `TORCHINDUCTOR_AUTOGRAD_CACHE=1` se activan
**únicamente** en `mps.py:118-119` y `ray.py:66-67`. No en el secuencial ni en
el Unificado.

Tiene sentido —los dos multiproceso necesitan que sus $K$ procesos compartan
artefactos compilados, cosa que un proceso único resuelve con la caché en
memoria de Dynamo—, pero es **otra diferencia de configuración entre estrategias
que no está declarada**, de la misma familia que `N1`.

Y **refuerza la conclusión de `J04-1`**: el *warm-up* se paga ~una vez por grafo
distinto en las cuatro estrategias, con mecanismo distinto en cada par —caché en
memoria para seq y unificado, caché FX en disco para MPS y Ray—. Nunca $K$
veces.

---

### R5 — El techo de potencia: la objeción es de divulgación, no de validez

**Estado**: verificado. **Toca**: `J07-1`.

#### Lo que el jurado supuso

Que la potencia relativa ≈1,00× en modelos grandes es «indistinguible de un
techo de 70 W de la T4», y que sin vatios absolutos ni *throttle reasons* no se
puede saber cuál de las dos cosas es.

#### Potencia media absoluta, calculada de los 432 grupos en T4

$P = E_{group}/T_{group}$, sólo Tesla T4, y para el Unificado sólo las
configuraciones de *features* completas:

| clase | seq | MPS | Ray | Unificado |
| --- | --- | --- | --- | --- |
| pequeños | 34,9 | 41,9 | **51,9** | 38,4 |
| medianos | 59,5 | 59,4 | 59,6 | 59,1 |
| grandes | 64,2 | 63,3 | 63,7 | 63,5 |

Global: $n=432$, mínimo 28,5 W, **máximo 67,1 W**. **TDP de la T4: 70 W.**

#### Veredicto: la alternativa del jurado NO se sostiene

En la clase grande las cuatro estrategias convergen a **63–64 W, que es el
90–92 % del TDP**. El máximo observado en todo el banco es **67,1 W: nunca llega
a 70**. Una placa clampeada contra su límite muestra una línea plana en el
límite, no una media 6 W por debajo con picos que tampoco lo tocan.

Así que la convergencia en modelos grandes **es un resultado, no un artefacto**:
con modelos grandes la GPU se satura de trabajo útil con cualquier estrategia, y
por eso las cuatro tiran parecido. La afirmación del documento sobrevive.

#### Y el texto es mejor de lo que el jurado dio a entender

`experiments.tex:747-755` **ya reporta la separación en modelos pequeños**, con
números: «1,46× en Ray, 1,25× en MPS y 1,05× en el Modelo Unificado», más los
casos de E09 y E15. Mis cifras absolutas concuerdan: Ray 51,9 W contra 34,9 W
del secuencial es 1,49×.

O sea: el documento **no esconde** que concurrir sí sube la potencia donde hay
margen. Lo dice y lo cuantifica.

#### Lo que queda, y por qué conviene hacerlo

La objeción se reduce a que **el lector no puede verificar nada de esto**: no
hay un solo vatio absoluto, ni el TDP, ni datos de *throttling* en las 110
páginas. La corrección que pedía `J07-1` —publicar potencias absolutas y el
límite— **convierte una objeción en una defensa**: los números muestran que no
está clampeada.

⚠️ **Caveat de mi cálculo**: $E = \bar{P}\cdot(t_{últ}-t_{prim})$ y $T_{group}$
es el reloj de pared, así que $E/T$ subestima $\bar{P}$ por un factor
$\approx(n-1)/n$. Para corridas largas —que son las de la clase grande— es
$<0{,}1$ %. Para las cortas llega al 4 %. No cambia la conclusión.

#### Referencia cruzada

`experiments.tex:747` dice «Sobre los once experimentos del banco». Es la misma
población indefinida de 11 que marca `J08-1`, y acá reaparece. Van juntas.

---

### R6 — Dispersión con $n=3$: el jurado exageró, pero encontró algo peor sin verlo

**Estado**: verificado. **Toca**: `J06-2`, `J06-4`, `F1`.

#### La dispersión real

Sobre 120 celdas con ≥2 repeticiones (T4, *features* completas, Ray a FIFO):

| | CV de $T_{group}$ entre repeticiones |
| --- | --- |
| mínimo | 0,04 % |
| **mediana** | **1,25 %** |
| p90 | 3,23 % |
| máximo | 14,29 % (E05, Unificado sin compilar) |

#### Los ordenamientos entre estrategias sí aguantan

Comparando el 1º contra el 2º de cada celda, contra
$\sqrt{s_1^2+s_2^2}$: **27 de 30 sobreviven**. El jurado dio a entender que el
capítulo ordena sobre ruido de forma sistemática, y no es así.

Los 3 que no aguantan hay que corregirlos:

| celda | 1º vs 2º | gap | ruido |
| --- | --- | --- | --- |
| E07 sin compilar | MPS vs Ray | 2,43 % | 2,44 % |
| E09 sin compilar | MPS vs Ray | 0,96 % | 2,68 % |
| E15 sin compilar | MPS vs Ray | 5,94 % | 7,64 % |

#### El caso E04 que citó el jurado: tiene razón, y no es lo que parecía

«1021 contra 1023 s» **no es una comparación entre estrategias**: es
**MPS compilado contra MPS sin compilar** en E04.

| | media | sd |
| --- | --- | --- |
| MPS, sin compilar | 1022,7 s | 5,2 |
| MPS, compilado | 1021,3 s | 5,3 |

La diferencia es **1,4 s contra un desvío de 5,2**. Es indistinguible, y
cualquier afirmación sobre si compilar ayuda o no en E04 no está sostenida.

#### Lo que el jurado no vio: la elección de planificador es un volado

`_best_scheduler` elige por menor $T_{group}$ medio. Contrastando su elección
contra el ruido de las repeticiones:

| exp | comp | elegido | 2º | gap | ruido | |
| --- | --- | --- | --- | --- | --- | --- |
| E12 | F | asha | hyperband | 4,3 s | 15,5 s | **azar** |
| E12 | T | asha | hyperband | 2,9 s | 21,6 s | **azar** |
| E13 | F | hyperband | asha | 25,5 s | 49,5 s | **azar** |
| E13 | T | asha | hyperband | 3,4 s | 60,0 s | **azar** |
| E14 | F | asha | hyperband | **0,5 s** | **26,4 s** | **azar** |
| E14 | T | asha | hyperband | 20,6 s | 17,6 s | |
| E15 | F | asha | hyperband | 73,2 s | 71,9 s | |
| E15 | T | hyperband | asha | 7,9 s | 31,1 s | **azar** |

**6 de 8 elecciones están decididas por ruido.** En E14 sin compilar, ASHA le
gana a hyperband por **0,5 s contra un desvío de 26,4** — y en E13 el ganador
directamente se da vuelta según se compile o no.

Entonces `_best_scheduler` no selecciona «el planificador más rápido»:
selecciona **el que ganó el volado en esta campaña**. Y después su energía, su
VRAM y su utilización se reportan como si la elección significara algo.

#### Consecuencia para `F1` y `J06-4`

Esto agrega un tercer problema a los dos que ya tenía `F1`:

1. **Correctitud**: criterio de selección ≠ métrica reportada (`J07-10`).
2. **Divulgación**: es un máximo sobre cuatro y no se dice (`J06-4`).
3. **Reproducibilidad** *(nuevo)*: la selección misma no es estable — 6 de 8
   picks son ruido, y un máximo sobre cuatro estimaciones ruidosas está
   **sesgado hacia arriba** por construcción. La fila «Ray» de la Tabla 5.2 es
   optimista por *winner's curse*, además de incomparable.

El arreglo de `F1` —dos filas, FIFO y el mejor— sigue siendo el correcto, pero
la fila «mejor» debería llevar la salvedad de que el planificador elegido no es
estadísticamente distinguible del segundo en la mayoría de las celdas.

---

### Qué cambia, concretamente

Un punto en `[>]` **no vale sin una línea acá**. Si sólo hay análisis, vuelve a
`[ ]` — el análisis sin bajada obliga a re-derivarlo todo en la fase 3.

#### Dos reglas de redacción, decididas por el autor (2026-09-09)

**1. El documento ya es largo: reemplazar antes que agregar.** El orden de
preferencia es *reformular una oración existente* → *agregar una cláusula* →
*agregar una oración* → *agregar un párrafo* → *agregar una tabla*. Sólo se baja
un escalón cuando el anterior no alcanza, y hay que poder justificar por qué.

Esto es más fácil de lo que parece **porque casi todas las verificaciones
salieron favorables**: «se verificó que $k^*$ fue siempre $K$» es una oración;
una tabla de $k^*$ por celda es media página que dice lo mismo.

**2. Nivel de mecanismo, no de API.** En el documento no van nombres de
funciones, banderas ni variables de entorno: van las **propiedades
metodológicas** que esos detalles implementan. «Las máscaras de *dropout* son
independientes entre sub-modelos», no `randomness="different"`. «La potencia del
dispositivo se muestrea cada 0,5 s», no `nvmlDeviceGetPowerUsage`.

El detalle de implementación **ya tiene su lugar: el repositorio**. La tesina
dice qué se garantiza; el código dice cómo. Duplicarlo sólo agrega páginas y
crea una segunda copia que se desactualiza.

#### La tabla

`R` = reemplaza texto existente (neto ≈ 0). `+f` = suma una frase o cláusula.
`+p` = suma un párrafo. Nada suma tablas.

| Punto | El problema, en una frase | Qué cambia | | Dónde |
| --- | --- | --- | --- | --- |
| `J03-O1` | La métrica energética usa el cociente equivocado y contradice al Cap. 4 | Reemplazar la oración por la definición operativa en muestras/J, sin mencionar *throughput*; y ajustar la ecuación de integración a lo que se calcula | **R** | `prev_concepts.tex` §3.10 |
| `J03-O2`·`J07-2` | La sección que el Cap. 5 llama «el procedimiento» no documenta ninguno | Una oración con lo que hace falta para reproducir: muestreo periódico de la potencia del dispositivo cada 0,5 s, energía de dispositivo y no de sistema, sin descontar el consumo en reposo. ⚠️ Falta la exactitud declarada por NVIDIA — es una cita | **+f** | `prev_concepts.tex` §3.10 |
| **X1**·`J04-3`·`J06-1` | No se sabe a qué concurrencia corrió cada estrategia | Una oración: las tres concurrentes ejecutaron los $K$ trabajos en simultáneo en todos los experimentos, salvo Ray compilado en E06, donde el presupuesto de memoria lo limitó a 13–14. **Sin tabla**: el dato es uniforme | **+f** | `experiments.tex` §5.1 |
| **N4** | El reparto de *workers* de carga es asimétrico y no se declara | Una oración en §5.1 con el reparto, y **reformular** en §4.5 la ventaja de la fusión para que nombre las dos fuentes —un contexto y un *pipeline* de datos— en vez de sólo la primera | **+f/R** | `experiments.tex` §5.1 + `method.tex` §4.5 |
| **N1**·`J05-3`·`J08-6` | «Compilar» significa dos cosas distintas según la estrategia | Reformular el pasaje de §4.5 sobre la rama compilada para que diga la cadena: la fusión exige lotes de tamaño fijo, eso permite capturar el paso en un grafo de ejecución, y esa captura excluye el solapamiento por flujos. En §5.8, una cláusula: se comparan despliegues completos, no tratamientos idénticos | **R/+f** | `method.tex` §4.5 + `experiments.tex` §5.8 |
| `J04-1` | §4.2 dice que el *warm-up* «se acumula linealmente» y es falso | Reescribir ese pasaje: el costo de compilar se paga una vez por grafo distinto y no una vez por trabajo, y cada corrida arranca con la caché fría | **R** | `method.tex` §4.2 |
| `J04-2` | El *baseline* nunca se caracteriza, y parece sub-configurado sin estarlo | Una cláusula: el secuencial recibe todos los núcleos del host. Y sumar tamaño de lote y épocas **a la Tabla 5.1 existente** | **+f** | `method.tex` §4.2 + Tabla 5.1 |
| `J04-12` | Faltan parámetros de instrumentación para reproducir | **Se absorbe en la oración de `J03-O2`** añadiéndole «con el mismo instrumento y período en las cuatro estrategias». Es favorable y no merece párrafo propio | **R** | — |
| `J05-19`·`J10-O4` | La independencia de máscaras de *dropout* se afirma sin decir de qué depende | Una cláusula donde ya se afirma: la vectorización se configura para que cada sub-modelo consuma su propio azar | **+f** | `method.tex` §4.5 + `appendix.tex` A.8 |
| `J06-2` | 3 ordenamientos y 1 afirmación caen dentro del ruido | Reformular esas cuatro afirmaciones como empate. La dispersión en sí es **F3** | **R** | `experiments.tex` §5.3 |
| `J07-1` | No hay un vatio absoluto, así que no se descarta que sea el techo | Una cláusula con el límite del dispositivo y el máximo observado. Las cifras por celda son **F4** | **+f** | `experiments.tex` §5.4 |
| `J07-9` | `samples/J` se usa como criterio de selección en HPO y no puede serlo | Reformular la conclusión: es diagnóstico del mecanismo; el criterio es la energía de completar la búsqueda, leída junto a la calidad hallada | **R** | `experiments.tex` §5.4 |
| `J07-15` | El $r=0{,}89$ se presenta como evidencia y es una identidad | Reformular: la energía se obtiene como potencia media por tiempo, así que la correlación verifica consistencia y no aporta evidencia | **R** | `experiments.tex` §5.4 |

**Balance**: 7 reemplazos, 6 cláusulas u oraciones sueltas, **cero párrafos
nuevos y cero tablas nuevas**. El neto sobre las 110 páginas es de unas pocas
líneas.

### R7 — Invariancia de la calidad: una parte falsa, y un arreglo que favorece

**Estado**: verificado. **Toca**: `J07-3`. **Abre**: `F5`.

El jurado hizo cuatro reclamos. **Tres son correctos y uno es falso** — y
justamente el más alarmante.

#### (a) «Concluye invariancia donde sólo hay ausencia de detección» — cierto

La sección se titula «Invariancia de la calidad» y concluye invariancia a partir
de no detectar diferencias. Es un salto epistémico real, y se arregla
reformulando: «no se detecta degradación por encima de $\delta$».

#### (b) «Banda mal escalada» — cierto, y arreglarlo **mejora el resultado**

`gen_quality.py:191` calcula la banda como $2\sigma$ **del baseline solamente**.
Para una diferencia de medias corresponde $2\sqrt{\sigma_b^2+\sigma_x^2}$.
Recalculado sobre los datos:

| rama | fuera de banda, como está | con la banda correcta |
| --- | --- | --- |
| sin compilar | 6 | **5** |
| compilada | **10** | **5** |

En la rama compilada, **la mitad de las detecciones son artefacto del
denominador equivocado**. Corregirlo es a favor del documento.

#### (c) «Sin test de equivalencia ni MDE» — cierto

Aunque tanto el código (`gen_quality.py:94`) como el texto (`:1111`) **ya
declaran** que la banda es indicativa y no un test formal. La honestidad está;
falta el número.

#### (d) «Las 12 de 12 celdas detectadas apuntan a peor calidad» — **falso, mal atribuido**

La frase «el apartamiento tampoco tiene signo» está en `:1159` y se refiere a la
**rama compilada**. Ahí los datos le dan la razón al texto: excluyendo las
celdas degeneradas quedan **4 negativas y 3 positivas** —E07 tiene las tres
estrategias por encima del baseline—. Hay signos de los dos lados.

Y para la rama **sin compilar**, el texto **ya dice la dirección**: `:1117`
escribe que en E14 «las tres estrategias **pierden** entre 0,7 y 1,4 puntos».
No la esconde.

Verificado: sin compilar, las 4 detecciones reales son **todas negativas** (E01
con MPS $-1{,}88$ y Ray $-1{,}32$; E14 con Ray $-0{,}83$ y el Unificado
$-0{,}67$). El jurado tenía razón en el patrón, pero **no** en que el texto lo
contradiga.

#### Lo que ningún jurado vio: la banda degenera en dos experimentos

En E05 y E06 el *baseline* da **exactamente el mismo accuracy en las tres
repeticiones**: $\sigma = 0$, y por lo tanto banda $\pm 0{,}00$ pp. Con ese
criterio **cualquier desviación dispara**: el Modelo Unificado en E05 queda
«fuera de banda» por $+0{,}08$ pp.

Son **6 celdas por rama** contaminadas así, y no miden nada. Peor: como el
apartamiento es positivo, inflan el conteo de detecciones con casos que no son
degradación.

#### Balance

Corregir (b) y la degeneración **reduce las detecciones y refuerza la
conclusión**. Lo que hay que ceder es (a): el título y la conclusión prometen
invariancia y la evidencia sostiene no-degradación detectable, que es una
afirmación más débil pero igual de vendible.

---

### R8 — El apéndice: un hueco confirmado y un error matemático

**Estado**: verificado. **Toca**: `J10-O1`, `J10-O2`, `J05-1`.

#### `J10-O1` — el hueco existe, y el acoplamiento de AMP también

La Tabla A.1 respalda «Trayectoria del optimizador — *Exactamente igual*» con la
Prop.~A.4. **Pero A.4 no prueba eso**: prueba que **sumar** no reescala el
gradiente, o sea qué se rompería si se promediara. Que el paso del optimizador
sea separable por bloque queda **asumido**.

La separabilidad es casi inmediata —si cada sub-modelo tiene su propio estado y
recibe su gradiente aislado (Lema A.1), la trayectoria coincide por inducción—
**pero la inducción se rompe con precisión mixta**:

- `unified.py:972-976`: **un solo `GradScaler` por *bucket***, compartido por
  los $K$ sub-modelos.
- `scaler.step()` **saltea el paso completo** si detecta inf/nan en cualquier
  gradiente. Un desborde en el sub-modelo $i$ **saltea la actualización de los
  $K$**.
- **15 de 17 experimentos usan AMP** (todos menos E05 y E06). El jurado acertó
  el número.

Es acoplamiento real entre sub-modelos, y no está en ninguna fila de A.1 ni de
A.7.

⚠️ **Hipótesis, no verificada**: con $K$ sub-modelos la probabilidad de que
alguno desborde es mayor que con uno solo, así que la corrida fusionada
probablemente saltea más pasos que la aislada. Eso iría en la dirección de las
**4 detecciones negativas** de la rama sin compilar (R7). El escalador no
registra los saltos, así que no se puede confirmar desde los CSV.

**Consistencia que apoya el mecanismo**: E05 y E06, los dos únicos sin AMP, son
exactamente los dos con banda degenerada ($\sigma=0$ entre repeticiones) que
aparecieron en `J07-3`. Sin escalador dinámico, el entrenamiento es determinista.

#### `J10-O2` — la Proposición A.4(3) es falsa

Dice: «Bajo AdamW, el decaimiento desacoplado no depende del gradiente, con lo
que no se reescala y la invariancia **se pierde** aun con $\varepsilon=0$».

Comparando pérdida promediada (gradiente escalado por $1/K$) contra aislada, a
la misma tasa $\eta$:

- Dirección de Adam con $\varepsilon=0$: **invariante** al escalado, por (2).
- Decaimiento desacoplado $-\eta\lambda\theta$: **no interviene el gradiente**,
  así que es **idéntico** en ambas.

El paso completo es **el mismo**. La invariancia **no se pierde** — y el motivo
es justamente el que la proposición da como causa de que se pierda.

Dónde sí se perdería: si el $1/K$ se compensara elevando la tasa a $K\eta$, el
decaimiento pasaría a $-K\eta\lambda\theta$.

⚠️ **La decisión de diseño no cambia**: sumar sigue siendo correcto por el punto
(1), que es donde SGD sí se rompe. Falla el enunciado, no el diseño.

---

### R9 — La síntesis: los números están bien, la figura no

**Estado**: verificado. **Toca**: `J08-1`. **Abre**: `F6`.

#### Los cuatro números **sí** se verifican — el jurado se equivocó

Reproducidos **exactamente** desde los CSV. Salen de la **rama sin compilar**,
sobre **E01–E11** (ensamble y validación cruzada, sin los cuatro de HPO):

| | sin compilar | compilado |
| --- | --- | --- |
| Unificado | med **1,14** · max **1,47** | med 1,66 · max 2,44 |
| MPS | med **2,07** · max **4,73** | med 2,19 · max 5,07 |
| Ray | med **2,20** · max 4,69 | med 2,15 · max 4,73 |

El texto dice «$1.14\times$ … en ninguno pasa de $1.47\times$, contra medianas de
$2.07\times$ en MPS y $2.20\times$ en Ray que llegan hasta $4.7\times$ en los dos
casos». **Los cuatro coinciden, y el 4,7 también.** No están en las Tablas 5.11
ni 5.7 porque ésas agregan con media geométrica sobre otros subconjuntos, pero
los números son correctos y computables.

#### Lo que sí falla, y una parte el jurado no la vio

1. **La población no se declara.** «Los once experimentos del banco» se lee como
   si el banco tuviera once. Son E01–E11, y la razón de excluir los de HPO
   —trabajo desigual— no está dicha. *(El jurado lo marcó.)*
2. **La rama tampoco se declara, y ésta es la que importa.** Son cifras **sin
   compilar**, donde el Unificado luce bastante mejor: mediana 1,14 contra 1,66
   compilando, y máximo 1,47 contra 2,44. **Compilar casi duplica su costo
   relativo en memoria**, y el párrafo que sostiene «su pico mediano es
   $1.14\times$» no lo dice. *(El jurado no lo vio.)*
3. **La figura no muestra lo que el texto le atribuye.** `fig:energy_vs_vram`
   es **un panel único con «(n=15)»**, sin desglose por clase de tamaño. El
   epígrafe dice «las mismas clases de tamaño y los mismos ejes **en los tres**»
   y el texto afirma que la concentración «es sistemática **en las tres clases
   de tamaño**». Ninguna de las dos cosas está en la imagen. Además el panel
   muestra 15 experimentos y el párrafo cita 11. *(El jurado lo marcó.)*

El punto 3 es un **desincronizado entre render y texto**: el epígrafe está
escrito para una figura de tres paneles que no es la que está incluida.

#### Lo decisivo: el párrafo contradice a la Tabla integral de su propia sección

§5.10 cruza las cinco dimensiones apoyada en la **Tabla integral**
(`tab:integral`), que referencia tres veces y que sostiene la guía de §5.11. La
lee **por filas** (`:1690`) y **por columnas** (`:1725`); de esa segunda lectura
salen dos observaciones, y la segunda es este párrafo.

La Tabla integral dice, para **Modelo Unificado sin compilar, VRAM**:

$$1{,}06 \qquad [\,0{,}68,\ \mathbf{1{,}82}\,]$$

y su leyenda aclara: «Cada celda es la **mediana** y, entre corchetes, el rango
**mínimo–máximo** sobre los experimentos».

El párrafo, tres páginas después: «su pico mediano es $1.14\times$ … y **en
ninguno pasa de $1.47\times$**».

**La tabla dice que el máximo llega a 1,82; el párrafo dice que ninguno pasa de
1,47.** Se contradicen dentro de la misma sección, y la contradicción se
verifica mirando dos números.

Encaja con el cálculo: sobre **quince** el máximo da **1,83** ≈ el 1,82 de la
tabla; sobre **once** da 1,47 = el del párrafo. **La tabla usa quince, el párrafo
once.** Los otros dos sí coinciden: el «4,7× en los dos casos» son los 4,73 de
MPS y 4,69 de Ray-mejor que la tabla reporta.

#### El arreglo se simplifica: que el párrafo cite la tabla

Las medianas del párrafo (1,14 / 2,07 / 2,20) **tampoco coinciden** con las de la
tabla (1,06 / 1,92 / 2,13) ni sobre la misma población, porque la tabla agrega
distinto.

Entonces lo limpio no es recalcular sino **que el párrafo cite los números de la
Tabla integral en vez de tener los suyos**: elimina la contradicción, alinea con
§5.2.1 y **quita texto en lugar de agregarlo**.

⛓️ Queda bloqueado por **F1**: la fila «Ray (mejor plan.)» de esa tabla es
justamente la que selecciona por tiempo.

#### Por qué once y sin compilar: no está declarado en ningún lado

**Deduje la población haciendo coincidir los números**, no leyéndola. Lo que se
puede reconstruir:

- **El «sin compilar» sale de la figura**: la que el párrafo cita es
  `workload_nocompile/energy_vs_vram.png`. El párrafo se escribió contra ese
  render.
- **Pero la figura dice «(n=15)» y el texto dice once.** El párrafo y la figura
  que invoca usan poblaciones distintas, en la misma oración.
- **§5.2.1 declara que son quince** para las cinco dimensiones, con tres
  apartamientos explícitos —ablación, planificadores que podan en §5.7, los dos
  de regresión— y la frase «**ninguno es tácito**». Éste sería un cuarto,
  tácito, y contradice esa promesa.
- **El motivo plausible de excluir HPO** —trabajo desigual— **no es consistente
  con el resto del capítulo**: la Tabla 5.8 sí tiene columna HPO para VRAM
  (Unificado 1,35, MPS 2,44).

#### Y recalcular sobre los quince casi no cambia nada

| sin compilar | E01–E11 (texto) | E01–E15 (convención y figura) |
| --- | --- | --- |
| Unificado | med 1,14 · **max 1,47** | med 1,20 · **max 1,83** |
| MPS | med 2,07 | med 2,10 |
| Ray | med 2,20 | med 2,25 |

Las medianas se mueven entre 0,03 y 0,06. **Lo único que cambia de verdad es el
máximo del Unificado: 1,47 → 1,83**, que es donde está la frase «en ninguno pasa
de $1.47\times$».

**Por eso el arreglo es recalcular sobre los quince y declarar la rama**, no
documentar una excepción: cuesta tres números y dos palabras, y queda alineado
con §5.2.1 y con la propia figura.

#### Veredicto

De bloqueante a **mayor**. La acusación grave —números no verificables— es
falsa. Quedan dos declaraciones faltantes y una figura que no corresponde.

---

### R10 — El cierre contradice a §5.11, confirmado en los tres puntos

**Estado**: verificado. **Toca**: `J09-1`.

`conclusions.tex:137-139`:

> «con las estrategias adecuadas —en particular **CUDA MPS para modelos medianos
> y grandes**, y el Modelo Unificado para cargas homogéneas de modelos
> pequeños— es posible obtener reducciones de tiempo de hasta $5.8\times$ y de
> energía de hasta $6\times$»

1. **El criterio contradice a §5.11, que lo dice explícitamente.**
   `experiments.tex:1856`: «la elección **no es el tamaño del modelo** sino el
   producto entre tamaño y $K$». Y `:1870`: «ninguna depende del tamaño del
   modelo por sí solo». El cierre usa exactamente el criterio que el capítulo
   anterior descarta con esas palabras.
2. **Los dos números son la misma celda.** Calculado: $5{,}78\times$ en tiempo y
   $6{,}11\times$ en energía, ambos **E06, Modelo Unificado, sin compilar**.
3. **MPS nunca se acerca.** Su máximo es $2{,}48\times$ en tiempo (E09) y
   $2{,}21\times$ en energía. Ray, $2{,}46\times$ y $1{,}77\times$.

El daño real es de lectura: la oración nombra a MPS primero y cierra con
$5.8\times$/$6\times$, y el lector los asocia. Pertenecen al Modelo Unificado en
una celda de modelos pequeños.

---

### R11 — BatchNorm de sub-modelos congelados: confirmado, y peor que el reclamo

**Estado**: verificado. **Toca**: `J05-2`. **Decisión pendiente del autor.**

#### El defecto, confirmado en el código

`unified.py:154-161` actualiza los estadísticos acumulados **sin condición
alguna**:

```python
running_mean.mul_(1.0 - momentum).add_(save_mean.detach().float(), alpha=momentum)
running_var.mul_(1.0 - momentum).add_(unbiased_var, alpha=momentum)
```

No aparecen $m_i$ ni $\eta$. Un sub-modelo «congelado» sigue acumulando, porque
su *forward* se mantiene a propósito para que la forma del tensor no cambie
(§4.5, `:596-605`). El diseño necesita el *forward*; lo que falta es enmascarar
la escritura de los *buffers*.

#### Lo que el jurado dijo mal: **sí** afecta números publicados

Su atenuante era «la máscara nunca se activa en la campaña». **Se activa en 24
de los 162 grupos del Modelo Unificado.**

| | modelos | épocas por sub-modelo | ¿BatchNorm? |
| --- | --- | --- | --- |
| **E16** (12 grupos) | lenet, **resnet18**, **resnet50** | 20 / 100 / 120 | **Sí — 20 + 53 capas** |
| E17 (12 grupos) | transformer, vgg16_cbam, xlm_roberta | 5 / 10 | **No** |

E17 se salva: `vgg16` de torchvision **no** lleva BatchNorm (verificado: 0
capas) y transformer y xlm\_roberta usan LayerNorm, que no tiene estadísticos
acumulados.

#### ⚠️ Corrección de mi propio análisis: el efecto es nulo

Primero escribí que esto «muerde en E16». **Afiné el mapeo y me equivoqué en dos
cosas.**

| modelo | épocas | ¿enmascarado? | ¿BatchNorm? |
| --- | --- | --- | --- |
| lenet | 20 | sí, 100 épocas | **no** — Conv→ReLU→Pool y tres Linear |
| **resnet18** | 100 | **sí, 20 épocas** | **sí, 20 capas** |
| resnet50 | 120 | no, es el más largo | sí, pero nunca se enmascara |

**Primer error**: dije «lenet y resnet18». LeNet no tiene BatchNorm, y resnet50
nunca se enmascara. El caso se da en **un solo sub-modelo de un solo
experimento**: resnet18 en E16, durante 20 de sus 120 épocas.

**Segundo error, el importante**: dije que sus *buffers* «derivaron». **No
derivan.** Los estadísticos son una media móvil de los del lote; al congelarse
el sub-modelo **sus pesos dejan de cambiar** —$m_i=0$ y tasa anulada, que es lo
que la Prop. A.5 verifica— y con pesos fijos sobre la misma distribución los
estadísticos del lote son **estacionarios**. La media móvil sigue corriendo pero
converge al mismo valor.

La diferencia contra el aislado es que éste corta en la época 100 con el valor
que tuviera y el fusionado promedia 20 épocas más sobre una cantidad
estacionaria: **una perturbación chica y sin sesgo**, si acaso mejor estimada.

**Conclusión**: el jurado acertó su conclusión —«ningún número publicado depende
de esto»— **con la premisa equivocada**. La máscara sí se activa; el efecto es
nulo por otra razón.

**Lo que queda es un defecto de descripción**: la Tabla A.1 pone el
congelamiento en *«Exactamente igual»* y estrictamente no lo es bit a bit,
porque los *buffers* siguen escribiéndose.

#### Qué está declarado y qué no — la distinción importa

**El texto sí trata BatchNorm, y bien** (`method.tex:806-852`): el conflicto de
dtypes bajo precisión mixta, que castear los *buffers* materializaría una copia
y perdería la actualización, y la solución de aplicar el momento de forma
explícita. Las ecuaciones (4.3)–(4.4) de `:829-830` son eso.

**Pero ése es otro problema**: cómo hacer que la actualización *funcione bajo
`vmap`*. Lo que falta es que esa actualización es **incondicional respecto de la
máscara** — en las ecuaciones no aparece $m_i$.

Y §4.5 `:596-605` describe que un sub-modelo terminado se enmascara ($m_i=0$,
tasa congelada) **manteniendo su *forward*** para que la forma del tensor no
cambie. Entonces **deja de aprender pero no deja de acumular**: sigue viendo
lotes hasta que termine el sub-modelo más largo del *bucket*.

⚠️ **Agravante**: `:843-849` afirma que «con eso queda cubierta la totalidad de
lo evaluado». El texto **reclama cobertura completa** justo en la dimensión
donde está el hueco.

#### La decisión: se arregla el código (2026-09-09)

**Ningún número publicado cambia**, y eso está verificado:

- La *accuracy* de E16 **no se reporta en ninguna parte de la tesina**. La tabla
  de ablación tiene columnas Tiempo, $U$, Eficiencia, VRAM y Speedup — **no
  tiene accuracy**. Y §5.2.1 declara que la campaña de ablación no se compara
  contra el resto del capítulo, así que E16 tampoco entra en §5.7.
- Los estadísticos de normalización afectan **la evaluación**, no el cómputo del
  entrenamiento: no tocan tiempo, energía, VRAM ni utilización.

Entonces **no hace falta re-correr nada**, y el arreglo es puro beneficio.

⚠️ **Y simplifica el texto en vez de complicarlo**: con el código arreglado, la
fila «Congelamiento de sub-modelos terminados» de la Tabla A.1 **pasa a ser
verdadera tal como está escrita**. En vez de agregar una salvedad sobre
BatchNorm, se corrige el mecanismo y el enunciado que ya existe queda bien.

Queda igual el reparo general de bit-exactitud —orden de reducciones bajo
`vmap`, 0,08 pp— que es `J10-O3` y va como cuarto bloque de A.1, no como
salvedad de esta fila.

⚠️ **Revisar aparte** la afirmación de cobertura de `method.tex:843-849` —«con
eso queda cubierta la totalidad de lo evaluado»—, que hoy se lee más fuerte de
lo que el mecanismo sostiene y con el arreglo pasa a sostenerse.

⚠️ **Nota de reproducibilidad**: tras el arreglo, re-correr E16 daría una
*accuracy* de resnet18 mínimamente distinta de la del CSV. Es irrelevante —no se
reporta— y la bit-exactitud nunca se prometió: §5.7 discute el no-determinismo
explícitamente.

---

### R12 — Diversidad del ensamble: el trabajo está hecho, está en el lugar equivocado

**Estado**: verificado. **Toca**: `J07-4`.

#### El camino barato del jurado está cerrado

Proponía calcular la *accuracy* del comité agregado porque serían «predicciones
ya guardadas o, en el peor caso, seis re-evaluaciones sin reentrenamiento».
**No hay ninguna de las dos cosas**: no existe `torch.save` en el código, no se
persisten pesos ni predicciones, y `master_individual.csv` guarda por trabajo
sólo escalares (`final_val_acc`, `final_val_loss`, `seed`, …). Medir el comité
exige **reentrenar los seis ensambles**, no reevaluarlos.

#### Pero el argumento ya está escrito — en el apéndice

`appendix.tex:326-341` desarrolla exactamente lo que el jurado reclama:

- **el mecanismo**: al compartir el *loader*, la diversidad pierde el orden y el
  aumento como fuentes y queda librada a la inicialización;
- **el signo**, sin ambigüedad: «menos diversidad, a igualdad de exactitud
  individual, **no puede mejorar** al comité»;
- **y la admisión**: «**Ninguna medición del Capítulo 5 es sensible a esa
  pérdida**: la evaluación de calidad reporta la exactitud de cada sub-modelo
  por separado».

#### El defecto real es de ubicación

**§5.7 nunca menciona la diversidad** —la palabra no aparece en toda la sección—
y concluye invariancia de la calidad midiendo sólo exactitud por sub-modelo. Un
lector que no llegue al Apéndice A se lleva una conclusión más amplia que la
evidencia, y el propio documento tiene el reparo escrito sesenta páginas
después.

**Arreglo**: una cláusula en §5.7 que remita a esa observación. El trabajo
intelectual está hecho; falta el puntero.

---

### R13 — Citas de Salus y Zico, verificadas contra los originales

**Estado**: verificado con acceso web. **Toca**: `J02-2`, `J02-3`, `J09-12`,
`J10-O12`.

#### `zico` — los tres campos están mal. El jurado acertó exacto

| | En `tesina.bib` | Real |
| --- | --- | --- |
| Autores | Kim, Gangmuk · Jeong, Jeongseob · Kim, Jinkyu · Park, Myeongjae | **Lim, Gangmuk · Ahn, Jeongseob · Xiao, Wencong · Kwon, Youngjin · Jeon, Myeongjae** |
| Título | *Toward GPU Utilization Efficiency for DNN Training* | ***Efficient GPU Memory Sharing for Concurrent DNN Training*** |
| Venue | NSDI 2021 | **USENIX ATC 2021** |

Los apellidos están cambiados uno por uno —Lim→Kim, Ahn→Jeong, Jeon→Park— y
falta un autor. **Lo marcaron tres jurados por separado** (`J02-3`, `J09-12`,
`J10-O12`) y los tres tenían razón.

Fuente: [USENIX ATC'21](https://www.usenix.org/conference/atc21/presentation/lim).

#### `salus` — el título **no** está inventado, es el de otra versión

El jurado dijo «título inventado». **No lo es.** *«Salus: Fine-Grained GPU
Sharing Among CNN Applications»* es el título real de una **versión previa de
2018** ([mlsys.org/Conferences/doc/2018/83.pdf](https://mlsys.org/Conferences/doc/2018/83.pdf)).

El error es de otro tipo: **la entrada empareja el título de 2018 con el venue
de 2020**. El de MLSys'20 es *«Salus: Fine-Grained GPU Sharing **Primitives for
Deep Learning Applications**»*
([proceedings.mlsys.org](https://proceedings.mlsys.org/paper_files/paper/2020/hash/d9cd83bc91b8c36a0c7c0fcca59228f2-Abstract.html)).

#### `J02-2` — las cifras: una confirmada mal, la otra sin poder verificar

El paper reporta: **3,19×** en tiempo medio de completitud, **2,38×** en
utilización para ajuste de hiperparámetros, y **42×** en utilización de
inferencia sobre no compartir — **7× sobre MPS**.

`related.tex:93-95` dice: «mejoras de entre $2\times$ y $7\times$ **en tiempo de
completitud de jobs**».

**Confirmado que está mal**: el 3,19× es tiempo de completitud; el 7× es
**utilización de inferencia frente a MPS**, otra métrica y otra carga.
Fundirlos en un rango «2×–7× en tiempo de completitud» atribuye al paper algo
que no dice.

⚠️ **Lo que NO pude verificar**: «utilización sostenida por encima del 80 %
frente al 30 % de la ejecución exclusiva». No aparece en el resumen ni entre las
cifras de titular, y dos búsquedas no lo encontraron — pero **no leí el paper
completo**, así que no puedo afirmar que no esté en una figura. Queda como
**sospechoso, no como refutado**.

---

### R14 — Las leyes de escala: reproducen exacto, pero son frágiles

**Estado**: verificado. **Cierra la familia 1**: `J06-5`, `J07-8`, `J08-5`.

#### Las seis reproducen exactamente

Ajuste OLS sobre log-log de las medias por celda, T4, *features* completas,
ambas ramas de compilación. **Los seis exponentes dan idénticos a los del
texto**, lo que confirma que es el mismo método — y por lo tanto que los IC y
$R^2$ de abajo aplican a ese ajuste.

| Ley | | $\alpha$ | IC 95 % | $R^2$ | texto |
| --- | --- | --- | --- | --- | --- |
| **Tiempo** | MPS | 0,12 | **[−0,03 · 0,27]** | **0,08** | K^0,12 ✓ |
| | Ray | 0,25 | [0,10 · 0,39] | 0,29 | K^0,25 ✓ |
| | Unificado | 0,54 | [0,27 · 0,81] | **0,35** | K^0,54 ✓ |
| **Energía** | MPS | 0,05 | **[−0,08 · 0,18]** | **0,02** | K^0,05 ✓ |
| **Memoria** | MPS | 0,70 | [0,58 · 0,81] | **0,83** | K^0,70 ✓ |
| | Ray | 0,57 | [0,43 · 0,71] | **0,69** | K^0,57 ✓ |
| | Unificado | 0,19 | [−0,04 · 0,42] | 0,09 | K^0,19 ✓ |

⚠️ **El jurado se equivocó al decir que no reproducen.** Reproducen perfectamente.
Lo que falla es otra cosa.

#### Lo que sí falla

**1. Las leyes de memoria son sólidas; las de tiempo no.** $R^2$ de 0,83 y 0,69
para MPS y Ray en memoria, contra **0,08 · 0,29 · 0,35** en tiempo. «Escala como
$K^{0.54}$» describe un ajuste que explica el 35 % de la varianza.

**2. El exponente clave se sostiene en un solo experimento.**

| Modelo Unificado, tiempo | $\alpha$ | IC 95 % | $R^2$ |
| --- | --- | --- | --- |
| con E06 | **0,54** | [0,27 · 0,81] | 0,35 |
| **sin E06** | **0,22** | **[−0,05 · 0,50]** | **0,09** |

Quitar **uno de quince experimentos** lleva el exponente de 0,54 a 0,22 y su IC
pasa a incluir el cero. Y el contraste que el capítulo declara resultado central
—0,54 contra 0,12 y 0,25— **se convierte en 0,22 contra 0,12 y 0,25**: el
Modelo Unificado deja de escalar mejor que Ray.

**3. Las leyes de Ray usan el mejor planificador por celda.** Verificado: con
FIFO el exponente de tiempo da 0,74 y con «el mejor» da 0,25, que es el
publicado. Heredan el *winner's curse* de **F1** *(R6: 6 de 8 elecciones son
ruido)*.

#### Lo que hay que hacer

**No corregir números** —son correctos— sino **reportarlos con lo que les
falta**: IC, $R^2$ y $n$; declarar que las de Ray se ajustan sobre el mejor
planificador; y **decir que el exponente del Unificado depende de E06**, con el
valor sin ese punto. Es lo que `J06-5`, `J07-8` y `J08-5` pedían, y ahora está
cuantificado.

⚠️ **Y conviene bajar el tono de «resultado central»**: las tres de memoria lo
aguantan, las tres de tiempo no.

---

### R15 — El denominador del *speedup*: el jurado se equivocó, y la conclusión aguanta

**Estado**: verificado. **Toca**: `J06-3`.

#### Los nueve recuentos reproducen

Con el denominador **que el epígrafe declara** —«respecto del *baseline*
secuencial **de su misma configuración**»— y Ray bajo el mejor planificador por
celda:

| | <0,9× | <0,75× | <0,5× | texto |
| --- | --- | --- | --- | --- |
| MPS | 28 | 22 | 3 | 28 · 22 · 3 ✓ |
| Ray | 28 | 23 | 3 | 28 · 23 · 3 ✓ |
| Unificado | 26 | 17 | 7 | 26 · 17 · 7 ✓ |

⚠️ **`J06-3` decía que «el denominador cambia sin que el texto lo señale».
Es falso: el epígrafe de la Figura 5.1 lo dice.** Los recuentos distintos que el
jurado obtuvo salen de usar el denominador de las tablas, que es otro.

#### Y con el otro denominador la lectura no cambia

Recalculado contra el secuencial **sin compilar**, que es el que usan las tablas:

| | <0,9× | <0,75× | <0,5× |
| --- | --- | --- | --- |
| MPS | 25 | 21 | 4 |
| Ray | 24 | 16 | 2 |
| Unificado | 21 | 14 | **6** |

La conclusión del párrafo —«MPS y Ray ganan más seguido y el Modelo Unificado
gana más fuerte»— **se sostiene con los dos denominadores**: 25 y 24 contra 21
en frecuencia, y 6 contra 4 y 2 por debajo de la mitad.

#### Lo que sí queda

1. **Ray usa el mejor planificador y no se dice.** Con FIFO los recuentos son
   8/3/1 sobre 8 corridas. Es **F1** por tercera vez —tras la Tabla 5.2 y las
   leyes de escala— y acá ni el epígrafe ni el texto lo mencionan.
2. **El cuerpo no repite el denominador.** `:347` dice «Sobre las treinta
   corridas … MPS baja del $0.9\times$ del tiempo secuencial en 28» sin el
   calificativo que está en el epígrafe. Como las tablas usan otro, el lector
   que compare los dos se pierde. **Una cláusula.**

---

### R16 — §5.9 contra §5.8: la misma medición con signo opuesto

**Estado**: verificado. **Toca**: `J08-4`.

La Tabla 5.10 es un **árbol acumulado**. En E06:

| configuración | *speedup* (acumulado) |
| --- | --- |
| Baseline | 1,00× |
| └ Vmap | 1,58× |
| ⠀⠀├ Streams | 1,60× |
| ⠀⠀└ **Compile** | **1,41×** |

El aporte **marginal** de compilar sobre su configuración padre es
$1{,}41/1{,}58 = 0{,}892$: **cuesta 10,8 %**.

Y las dos secciones dicen cosas opuestas sobre esa misma celda:

- `experiments.tex:1349` (§5.8): «…y **cuesta un 11,4 % en E06**» ✓
- `experiments.tex:1628` (§5.9): «En E12 **aporta** $1.12\times$ y en E06
  $1.41\times$, por debajo del $1.60\times$ que allí logran los *streams*» ✗

§5.9 **lee la columna acumulada como si fuera marginal**. El verbo «aporta»
convierte un costo del 11 % en una ganancia del 41 %.

#### La bajada

**Reformular §5.9**, que es más barato que tocar la tabla:

> …En E12 ~~aporta $1.12\times$ y en E06 $1.41\times$, por debajo del
> $1.60\times$ que allí logran los *streams*~~ **la rama compilada alcanza
> $1.12\times$ sobre el *Baseline* y en E06 $1.41\times$; medida contra su
> configuración padre, sin embargo, compilar sobre la ruta vectorizada **cuesta**
> un 11 % en E06, que es lo que reporta §5.8**.

⚠️ **Y revisar el resto del párrafo con el mismo criterio**: todas sus cifras
son acumuladas y el texto las lee como aportes. El $2.25\times$ de E15 y el
$0.91\times$ de E01 tienen el mismo problema.

Alternativa más cara: **agregar una columna marginal a la Tabla 5.10**, que es
código y arrastra render.

---

### R17 — §5.6: el texto da medias y la tabla medianas

**Estado**: verificado. **Toca**: `J07-5`, `J07-6`.

Recalculado sobre T4, sin compilar, Ray a FIFO, por tipo de carga:

| | ensamble | CV | HPO | |
| --- | --- | --- | --- | --- |
| Ray | 77,5 / **86,2** | 83,7 / **93,0** | 81,8 / 92,6 | media / mediana |
| MPS | **61,8** / 77,0 | **67,6** / 73,2 | **66,0** / 65,4 | |
| Unificado | **54,4** / 62,4 | **51,8** / 55,6 | **46,1** / 46,7 | |

- **El texto** (`:951-955`) dice «Ray 78, 84 y 73; MPS 62, 68 y 66; el Modelo
  Unificado 54, 52 y 46». **Ocho de nueve coinciden con las medias**, al decimal.
- **La Tabla 5.8** da 86,2 / 93,0 / 80,4 · 76,7 / 72,7 / 65,7 · 62,7 / 56,1 /
  46,8, y su leyenda dice **«Mediana de la utilización media»**.

**Son las mismas celdas con estadísticos distintos, y ninguno de los dos textos
lo advierte.**

⚠️ **Y el orden se invierte.** En MPS: por medias, ensamble 61,8 **<** CV 67,6;
por medianas, ensamble 77,0 **>** CV 73,2. Un lector que cruce el párrafo con la
tabla obtiene ordenamientos opuestos para la misma estrategia.

*(La única celda que no reproduce es Ray/HPO —73 en el texto contra 81,8 en mi
media— porque filtré a FIFO y el texto usa el mejor planificador. Es **F1** por
cuarta vez.)*

#### La bajada

Usar el mismo estadístico en los dos lados, o **decir «en media» cada vez** en
el párrafo. Y unificar el agregado de las tres tablas resumen, o explicar por
qué la utilización lleva mediana y la energía media geométrica.

**`J07-6`** es el mismo defecto sobre otro eje: los agregados por clase de
tamaño se calculan sobre subconjuntos distintos —once o quince— sin decirlo.
**Es la misma población indefinida de `J08-1`**, y se arregla igual: fijar un
conjunto por afirmación y nombrarlo.

---

### R18 — Los tres críticos que faltaban

**Estado**: verificado. **Toca**: `J08-16`, `J10-O3`, `J10-O5`.

#### `J08-16` — dos de tres son falsa alarma

| Reclamo | Veredicto |
| --- | --- |
| «corregir el 10 % por el valor de la fila que se cite» | ✗ **Está bien.** `:1575` cita $0.90\times$, que es la fila **Vmap** de E01, y la oración habla de Vmap |
| «ajustar el rango a 2.83» | ✗ **Ya es 2,83.** Verificado: E14 da 1,508 y E15 2,829 con el mejor planificador → «de $1.51\times$ a $2.83\times$» reproduce exacto, y coincide con la Tabla integral |
| «'orden de magnitud' → 'más del doble'» | ✓ **Correcto.** `:1627` llama «cambio de orden de magnitud» a $2.25\times$. Un orden de magnitud es 10× |

Queda **una** corrección de una palabra.

#### `J10-O5` — confirmado: la proposición no cubre la validación cruzada

`prop:apx:idx` enuncia: «**Si $y \in \mathbb{R}^{B}$ es la etiqueta
compartida**, el vector `y.repeat(K)` tiene en la posición $r=iB+j$ el valor
$y_j$». Prueba el emparejamiento **sólo para el caso de etiqueta compartida**.

En validación cruzada cada pliegue entrena sobre su partición y sus etiquetas:
el tensor es $Y \in \mathbb{R}^{K\times B}$, no `y.repeat(K)`. **La proposición
no cubre E07–E11**, cinco de los quince experimentos.

**Bajada**: enunciarla sobre $Y$ aplanado *row-major* —el caso general— y
presentar `y.repeat(K)` como el caso particular $Y[i,:]=y$ del *loader*
compartido. **Dos líneas más y cubre las tres cargas.** Va con `J05-5`.

#### `J10-O3` — confirmado: se declara exhaustiva y omite la que sí se mide

A.7 abre con «**Quedan tres diferencias**» y enumera orden de *minibatches*,
azar del dispositivo y muestras por época.

**Falta el orden de reducciones bajo `vmap`** — que es **la única de todas que
la tesina efectivamente mide**: 0,08 pp en §5.7. Y también la ruta de
normalización bajo AMP y la selección de algoritmo de cuDNN.

**Bajada**: sustituir «quedan tres» por la lista real, y **agregar un cuarto
bloque a la Tabla A.1 — «igual en aritmética exacta, no bit a bit»** — que las
recoja, remitiendo a E05/E06 como su cuantificación.

⚠️ **Es una corrección que fortalece el apéndice**: el número existe, es chico y
está medido. Hoy el documento lo tiene y no lo usa. Va con `J03-O22`, que marca
la misma afirmación en `prev_concepts.tex:452`.

---

### R19 — Capítulo 3: los verificables

**Estado**: verificado. **Toca**: `J03-O5`, `O9`, `O10`, `O12`, `O16`, `O19`.

#### `J03-O5` — el número está fuera por un orden de magnitud

El registro de perfiles del propio banco (`fugue/registry/ram_profiles.json`)
mide ResNet-50 sobre T4:

| | VRAM medida |
| --- | --- |
| `resnet50__cifar10` | **443 MB** |
| `resnet50__cifar100` | **446 MB** |
| `resnet18__cifar10` | 229 MB |

**La tesina dice 5 GB.** De ahí la contradicción con E04/E11: cinco ResNet-50
son 2,2 GB en una T4 de 16 GB, no 25.

La cifra de 5 GB corresponde a otra resolución y otro lote —ImageNet a
224×224— y el banco corre CIFAR a 32×32. **Bajada**: dar la cifra con su
resolución y su lote, o usar directamente la medida, que el repo ya tiene.

#### `J03-O19` — verificado, y sale a favor

`training.py:254` fija `pin_memory = (device.type == "cuda")` y `:104` hace
`.to(device, non_blocking=True)`. **Las dos condiciones están cumplidas.**
La objeción era que `pin_memory` por sí solo no solapa; acá no está solo.
**Bajada**: nombrar las dos juntas, que es más corto que explicar la que falta.

#### Los otros cuatro

**`J03-O9`** — `vmap` no despacha «un único *kernel*»: uno por operador.
Corregir en los dos lugares, mencionar el *fallback* a bucle cuando no hay regla
de *batching*, y `torch.func.stack_module_state`, que es el compañero canónico.
**Va con `J05-6`, que es la misma frase en §4.5.**

**`J03-O10`** — «decenas de µs» por lanzamiento de *kernel* sobreestima en un
orden de magnitud: son **unos pocos µs**. ⚠️ La magnitud sostiene la
justificación de la rama compilada, así que conviene **medirla en la T4** en vez
de citarla — o citar una fuente y no dar un número propio.

**`J03-O12`** — reemplazar «JIT tracing» por la descripción correcta
—transformación de *bytecode* con *guards*, *graph breaks* que parten el
grafo— y agregar las recompilaciones, que §5.8 invoca. **La política de caché
ya está resuelta en `J04-1`**: fría por invocación, caliente dentro de la
corrida.

**`J03-O16`** — «la única observable de ocupación sin instrumentar el código»
es falso: **DCGM expone `SM_ACTIVE` y `SM_OCCUPANCY` por muestreo, sin
serializar**. Acotar a «la única disponible en la instrumentación adoptada» y
decir por qué no se usó DCGM. **Va con `J09-10`**, que es la misma corrección en
el trabajo futuro.

---

### R20 — §4.6, §4.7 y las citas que quedan

**Estado**: verificado lo del repo; las citas **sin verificar** y marcadas.
**Toca**: `J05-4`, `J05-9`, `J05-10`, `J05-11`, `J04-7`, y el bloque de citas.

#### `J05-10` — $T_{\text{group}}$ excluye el arranque de cada estrategia

§4.7 lo define «desde el inicio del primer *job* hasta el fin del último», y el
código es consistente con eso: el reloj arranca **después** del arranque propio
de cada estrategia.

| | dónde arranca `t0` | qué queda afuera |
| --- | --- | --- |
| seq | `seq.py:54` | nada |
| MPS | `mps.py:222` | el *daemon*, que es externo |
| **Ray** | `ray.py:506` | **`ray.init()`, en `:481` — el arranque del clúster** |

⚠️ **Y en Ray es por grupo**: `ray.init()` y `ray.shutdown()` están dentro de la
ejecución. Un usuario que corra un solo grupo paga ese arranque en reloj de
pared y **la métrica no lo cuenta**. Es una exclusión que favorece a Ray y no
está declarada.

**Bajada**: decir explícitamente qué eventos delimitan $T_{\text{group}}$ y que
el arranque propio de cada estrategia queda fuera. **Media docena de líneas**, y
conecta con `J04-6`.

#### Los otros cuatro del capítulo 4

**`J05-4`** — el estimador se declara transversal y §4.5 no lo menciona.
**Ya resuelto por `R4`**: `max_parallel == K` en 412 de 414, así que la
respuesta es «el Modelo Unificado fusiona los $K$ sin control de admisión, y en
la práctica coincidió con $k^*$ en todos los experimentos salvo dos». Una
oración.

**`J05-9`** — §4.7 lista métricas de nivel de *job* que §5.1 declara no
atribuibles bajo concurrencia. Marcar cuáles valen bajo qué estrategia: tiempo,
muestras, épocas, *accuracy* y pérdida **siempre**; VRAM, energía y utilización
**sólo bajo el secuencial**. **Y remitir a §5.1 en vez de contradecirla.**

**`J05-11`** — «las cuatro estrategias procesan exactamente las mismas
muestras» es falso por `drop_last`. **Ya cuantificado en `J10-O9`**: 80 muestras
en E01, 0,16 %. Decir qué estrategias lo usan y reportar las muestras
efectivamente procesadas, que el CSV ya trae en `total_samples`.

**`J04-7`** — asimetría de implementación entre MPS y Ray: proceso nuevo por
*job* contra actor persistente con caché de *loaders*. **Declararla en §4.3/§4.4
con su costo por *job***, o descontarla al comparar tiempos. Hoy aparece sólo en
una subordinada del Capítulo 5.

#### El bloque de citas — ⚠️ **NO verificadas**

`J02-12` (MISO) · `J02-13` (UnifiedNN) · `J02-14` (MLPerf Power) · `J02-15` ·
`J02-17` · `J02-18` · `J05-13` · `J05-15` · `J10-O11`.

Cada una tiene una corrección propuesta por su jurado, **y no las verifiqué
contra los originales**. Dado que de las cuatro que sí verifiqué —Salus, Zico,
HFTA, Zeus— **dos correcciones del jurado resultaron imprecisas** (el título de
Salus no estaba inventado; las cifras de HFTA que citaba no coincidían con la
fuente), **no corresponde copiarlas**.

**Van todas a un solo pase de verificación bibliográfica**, con el PDF de cada
paper delante. Es trabajo mecánico pero no automático.

---

### R23b — Los cinco del Capítulo 3, corregidos con las observaciones del autor

⚠️ **Reemplaza a R23.** Cuatro de las cinco propuestas originales estaban
sobredimensionadas: el autor señaló que el material **ya existe** en el
documento, sólo que en otro lugar o con otro nombre. **El costo baja de ≈1
página a una subsección más tres reemplazos.**

#### `J03-O3` — renombrar la sección, no agregarle nada

§3.2 **declara su propio alcance en la primera oración**: «el que gobierna
cuántos trabajos caben simultáneamente en una GPU es **la huella de memoria**,
que conviene desglosar». Y eso es exactamente lo que hace.

**El título es lo que no corresponde**, no el contenido:

> ~~Entrenamiento de redes neuronales~~ → **Huella de memoria del entrenamiento**

**Queda sólo** definir *backward pass* la primera vez que se lo usa, en el ítem
de activaciones donde ya aparece. Una cláusula.

#### `J03-O4` — mover la definición que ya existe

`method.tex:741-746` define precisión mixta **bien**, pero **dentro de §4.5**,
como si fuera un detalle del Modelo Unificado. La usan **15 de 17 experimentos
bajo las cuatro estrategias**.

**Mover ese pasaje a §3.2**, donde encaja solo: la precisión mixta parte a la
mitad las activaciones, que son el rubro dominante del desglose de huella. En
§4.5 queda la remisión. **Cero texto nuevo.**

#### `J03-O6` — usar el marco que el Capítulo 2 ya estableció

⚠️ **Corregido por el autor.** `related.tex:1-6` abre así:

> «…ha sido abordado desde **distintos niveles de la pila de software** …
> organizados según el nivel en el que operan: mecanismos de partición **a nivel
> de *driver***, sistemas de **planificación y gestión de recursos**, esquemas de
> unificación **a nivel de *framework***…»

Y las secciones §2.1, §2.2 y §2.3 son exactamente ésas. **El marco existe y
mapea uno a uno con las tres estrategias**: *driver* → MPS, orquestación → Ray,
*framework* → Modelo Unificado.

§3.1 usa otro que deja a Ray afuera: «exige **una de dos cosas**: unificar los
contextos … o alojar todos los entrenamientos dentro de un único proceso». Ray
no hace ninguna de las dos.

**Reemplazar el cierre de §3.1 por el marco del Capítulo 2**:

> De ahí que compartir una GPU entre varios entrenamientos se aborde desde tres
> niveles de la pila, que son los que organizan el
> Capítulo~\ref{sec:related}: **unificar los contextos** de procesos distintos,
> que opera a nivel de *driver* y es lo que hace MPS
> (§\ref{sec:prev:mps}); **alojar todos los entrenamientos en un único proceso y
> un único contexto**, que opera a nivel de *framework* y es la vía de la fusión
> de modelos (§\ref{sec:prev:fusion}); y **decidir qué se lanza y cuándo**, que
> no cambia el mecanismo de compartición sino su gobierno, y es el nivel en el
> que opera un orquestador como Ray (§\ref{sec:prev:ray}).

**No inventa nada**: alinea §3.1 con el Capítulo 2 y encuadra la comparación de
cuatro estrategias del Capítulo 5.

#### `J03-O7` — el único que sí necesita texto nuevo

⚠️ **Ampliado por el autor**: además de presentar Tune, hay que **decir qué usa
cada carga**. Verificado que `method.tex:272-291` **ya lo declara bien** —*pool*
de actores para ensamble y CV, sistema de *trials* para HPO, con el motivo— pero
**§3.8 nunca presenta Tune**, así que cuando §4.4 lo nombra el lector no tiene
referente. Subsección al final de §3.8, con la misma extensión que §3.7 le da a
MPS:

> **Ray Tune.** Sobre las primitivas anteriores, Tune agrega la abstracción de
> una búsqueda: el usuario define una función entrenable y un espacio de
> configuraciones, y Tune instancia un *trial* por configuración, cada uno sobre
> su propio actor. Los recursos que un *trial* declara —fracciones de GPU y de
> CPU— determinan cuántos pueden coexistir, y ese límite fija la concurrencia
> efectiva.
>
> Lo que distingue a Tune de un *pool* de actores es que un *trial* puede
> **pausarse**: al terminar cada época reporta su métrica y guarda su estado, y
> el planificador decide si continúa, se detiene o cede su lugar. Ese ciclo de
> reporte, guardado y reanudación es lo que los planificadores de
> §\ref{sec:prev:hpo} necesitan para descartar configuraciones sin desperdiciar
> el trabajo hecho.
>
> **Las dos vías se usan en este trabajo según la carga**: ensamble y validación
> cruzada sobre un *pool* de actores, donde todos los trabajos deben completarse
> y no hay nada que podar; búsqueda de hiperparámetros sobre *trials* de Tune,
> donde la poda es el punto. La §\ref{sec:method:ray} desarrolla la distinción.

#### `J03-O23` — descartado, verificado

⚠️ **La pregunta del autor —«¿quién necesita esos preliminares?»— tenía la
respuesta adentro: nadie.** Busqué el uso aguas abajo de jerarquía de memoria,
L2, memoria compartida y ancho de banda:

- `method.tex`: **cero** menciones
- `experiments.tex`: **dos**, y ninguna es análisis — `:13` es la ficha técnica
  de la T4 y `:1776` una mención de pasada a la contención

Los modos de cómputo ya están en §5.1. **Se descarta entero**, salvo definir
*pérdida fusionada* antes de nombrarla, en §3.9:

> Se llama **pérdida fusionada** a evaluar en una sola operación la pérdida de
> los $K$ sub-modelos, en lugar de $K$ operaciones independientes que después se
> suman.

#### Balance

| | Antes | Ahora |
| --- | --- | --- |
| `J03-O3` | media página de autograd | **renombrar la sección** |
| `J03-O4` | un párrafo nuevo | **mover el que existe** |
| `J03-O6` | una oración inventada | **alinear con el Capítulo 2** |
| `J03-O7` | media subsección | media subsección *(la única que suma)* |
| `J03-O23` | dos párrafos | **descartado** |

**La decisión (a)/(b)/(c) de R21 se disuelve**: queda una sola subsección, y las
cuatro observaciones del autor la justificaron.

---

### R23 — Borradores de la opción (b) del Capítulo 3

Redactados para que la decisión de **R21** sea elegir y no escribir. **Si se
elige (a) se amplían; si se elige (c) se descartan.**

#### `J03-O3` — autograd, al inicio de §3.2

> El entrenamiento procede por iteraciones sobre *minibatches*. En cada una, el
> paso hacia adelante evalúa el modelo y calcula la pérdida; el paso hacia atrás
> propaga las derivadas de esa pérdida respecto de cada parámetro; el
> optimizador aplica la actualización y los gradientes se ponen en cero antes de
> la iteración siguiente. La derivación es automática: el paso hacia adelante
> **construye** un grafo de operaciones que el paso hacia atrás **consume** en
> orden inverso. De ahí se sigue un hecho que gobierna el consumo de memoria de
> todo este trabajo: los resultados intermedios del paso hacia adelante **no
> pueden liberarse** hasta que el paso hacia atrás los haya usado, de modo que
> un entrenamiento retiene en memoria las activaciones de todo el lote.

#### `J03-O4` — precisión mixta, a continuación

> Las GPU modernas ejecutan las operaciones densas mucho más rápido en media
> precisión que en simple, y el entrenamiento aprovecha esa diferencia
> calculando el paso hacia adelante y hacia atrás en media precisión mientras
> conserva una copia de los parámetros y los estadísticos acumulados en simple.
> El riesgo es el rango: los gradientes pequeños se vuelven cero en media
> precisión. Para evitarlo se multiplica la pérdida por un factor de escala
> antes del paso hacia atrás y se lo divide después, con el factor ajustándose
> solo: si una iteración produce valores no representables, **se descarta esa
> actualización** y el factor baja. Los experimentos de este trabajo usan
> precisión mixta salvo los dos de regresión.

*(La última oración es la que `J10-O1` necesita para nombrar el descarte.)*

#### `J03-O7` — Ray Tune, subsección al final de §3.8

> **Ray Tune.** Sobre el modelo de actores de Ray, Tune agrega la abstracción de
> una búsqueda: el usuario define una función entrenable y un espacio de
> configuraciones, y Tune instancia un *trial* por configuración, cada uno sobre
> su propio actor. Los recursos que un *trial* declara —fracciones de GPU y de
> CPU— determinan cuántos pueden coexistir, y ese límite es el que fija la
> concurrencia efectiva de la estrategia. Lo que distingue a Tune de un simple
> lanzador es que un *trial* puede **pausarse**: al terminar cada época reporta
> su métrica y guarda su estado, y el planificador decide si continúa, se
> detiene o cede su lugar. Ese ciclo de reporte, guardado y reanudación es lo
> que los planificadores de la §\ref{sec:prev:hpo} necesitan para descartar
> configuraciones sin desperdiciar el trabajo ya hecho.

#### `J03-O6` — una oración cerrando §3.1

> Conviene distinguir dos planos. Los mecanismos anteriores comparten **el
> dispositivo**: unifican contextos o unifican procesos. La orquestación es un
> eje **ortogonal**: no cambia cómo se comparte la GPU, sino qué se lanza y
> cuándo. Las cuatro estrategias que compara este trabajo combinan ambos planos,
> y la §\ref{sec:exp:setup} precisa qué configuración de dispositivo acompaña a
> cada una.

#### `J03-O23`, sólo la parte necesaria — en §3.9

> Se llama **pérdida fusionada** a evaluar en una sola operación la pérdida de
> los $K$ sub-modelos, en lugar de $K$ operaciones independientes que después se
> suman.

**Se descartan** de `O23` la jerarquía de memoria y el *roofline* —el Capítulo 5
no los usa— y los modos de cómputo, que ya están en §5.1.

---

### R24 — Las dos de alcance, con sus opciones redactadas

#### `J01-9` — el objetivo general no admite verificación

**Opción 1 — declarar preguntas de investigación** *(recomendada)*. Tres
oraciones después del objetivo general, y las tres **ya están respondidas** en
el Capítulo 5:

> El trabajo se organiza alrededor de tres preguntas: ¿existe una estrategia que
> domine a la vez en tiempo y en energía? ¿coincide el ordenamiento por tiempo
> con el ordenamiento por energía? ¿altera la concurrencia la calidad del
> entrenamiento por encima de la variabilidad del propio *baseline*? Las tres se
> responden en el Capítulo \ref{sec:experiments}.

**Opción 2 — no tocar**, y aceptar que el objetivo es de actividad. Al final del
documento no habrá forma de decir que no se cumplió, **que es exactamente lo que
un jurado señala**.

#### `J01-17` — el título dice «paralelismo» y el trabajo hace concurrencia

**Opción 1 — una línea en la Introducción** *(recomendada)*: declarar el uso.

> A lo largo del trabajo se habla de **concurrencia** y no de paralelismo: los
> entrenamientos comparten un mismo dispositivo y progresan de forma
> entrelazada, que es un régimen distinto del paralelismo de datos o de modelo
> sobre varios aceleradores.

**Opción 2 — cambiar el título.** No es exigible a esta altura, y el título ya
está registrado.

---

### R29 — `S1`: el resultado. **El tope no explica nada**

**Corrido y cerrado el 2026-09-10.** Datos crudos en
`thesis/docs/s1/s1_mps_nocap.csv`.

#### Los tres, contra la campaña

Una corrida sin tope por experimento, comparada contra la media de las tres
repeticiones con tope, y contra la banda de $3\sigma$ **declarada antes de
correr**:

| exp | tope que tenía | $T$ campaña | $T$ sin tope | $\Delta$ | banda | |
| --- | --- | --- | --- | --- | --- | --- |
| **E01** | 33 % de SMs | 145,1 s | 147,6 s | **+1,8 %** | ±4,6 % | dentro |
| **E06** | **6 % de SMs** | 44,9 s | 45,0 s | **+0,2 %** | ±2,7 % | dentro |
| **E12** | 16 % de SMs | 164,8 s | 162,1 s | **−1,6 %** | ±2,9 % | dentro |

**Los tres caen dentro de la banda.** Y en dos de tres el signo es
**adverso**: sin tope tarda levemente *más*.

#### El caso que decide

**E06 tenía el 6 % de los multiprocesadores y sin tope tarda lo mismo**: 45,0
contra 44,9 segundos. Darle **dieciséis veces más** capacidad de cómputo no
movió nada.

Si el tope no aprieta ahí, no aprieta en ningún régimen del banco.

#### Qué se escribe ahora

La salvedad de MPS **cambia de naturaleza**. Ya no es «cota inferior de holgura
desconocida» sino:

> El tope se adoptó para hacer explícito el nivel de concurrencia. Un sondeo
> posterior sobre tres experimentos —el de mayor concurrencia entre ellos, donde
> el tope deja el 6 % de los multiprocesadores por cliente— **no detectó
> diferencia por encima de la variabilidad entre corridas** al retirarlo. El
> barrido completo queda como línea futura.

⚠️ **Y hay que decir que fue una corrida por celda y no tres.**

Eso cierra `J04-4`, `J03-O15`, `J06-10` y `J09-7` **con evidencia** en lugar de
con una salvedad.

#### El hallazgo colateral: corrobora `N4`

E06 corre con la GPU al **15,6 %** y **darle 16× más SMs no cambia el tiempo**.
El cuello no son los multiprocesadores.

¿Dónde está? En que E06 bajo MPS son **15 procesos con 1 *worker* de carga cada
uno sobre 8 núcleos** — que es exactamente lo que **`N4`** identifica. El sondeo
no sólo descarta el tope: **apunta a lo que sí explica la derrota de MPS en
E06**, y eso ya está documentado.

#### Dos cosas que NO se pueden concluir

⚠️ **La energía de E06 bajó 12,9 %** (1 559 → 1 358 J) **con el tiempo igual**,
o sea potencia media más baja: 34,7 W contra 30,2 W. **Con $n=1$ no se puede
separar** del ruido térmico o de instancia. **No se reporta.**

⚠️ **El «fuera de banda» de VRAM en E06 es un artefacto**: la campaña dio el
mismo valor en las tres repeticiones, $\sigma = 0$, y cualquier desviación
dispara. **Es el mismo defecto de banda degenerada que `F5` corrige** — apareció
solo, en vivo, lo que confirma que el arreglo hace falta.

#### Trazabilidad

- Entorno: la VM de la campaña, con su código congelado, T4 y driver 610.57.04,
  torch 2.11.0+cu130 — **idénticos al CSV**.
- Cambio: una guarda aditiva sobre `mps.py:65`; sin la variable de entorno el
  comportamiento es el de la campaña.
- **Restaurado**: `mps.py` y los dos master CSV volvieron a su estado original,
  verificado por `diff`. **La campaña quedó intacta.**
- **Infraestructura eliminada**: instancia y disco borrados; el proyecto quedó
  sin recursos facturables.
- **Evidencia conservada**: `thesis/docs/s1/s1_mps_nocap.csv` (las tres filas) y
  `smoke_nocap.log`. 1,3 KB entre los dos.

⚠️ **El entorno de la campaña ya no existe** (decisión del autor, 2026-09-10):
la VM, su disco y el tarball con el código congelado se eliminaron. Reproducir
cualquier corrida exigiría **reinstalar el entorno desde cero**, y el CSV
**no registra el commit ni la versión de `fugue`** — sólo torch, CUDA y driver.

Esto **no afecta a nada de lo decidido**: `S1` era la única corrida prevista y
está hecha. Pero conviene tenerlo presente si en algún momento se quiere volver
sobre los datos, y **refuerza el pedido de `J04-14`** de declarar en el
documento qué versión del banco produjo la campaña.

---

### R28 — `S1`: cómo se corrió

**Ejecutado el 2026-09-10.** Registro de qué se hizo, para que el resultado sea
auditable.

#### El entorno: es el de la campaña, no una reconstrucción

La VM de la campaña seguía existente y apagada, no borrada:

| | |
| --- | --- |
| Instancia | `fugue-t4-compile-rerun`, `europe-central2-c` |
| Máquina | `n1-standard-8` — **8 vCPU, que es el `cpu_cores` del CSV** |
| GPU | **Tesla T4, driver 610.57.04** — idéntico al CSV |
| Torch | **2.11.0+cu130, CUDA 13.0** — idéntico al CSV |

⚠️ **Y el código es el de la campaña, congelado.** `~/fugue` **no es un checkout
git**: salió del tarball `fugue_campaign.tar.gz`, con layout `core/`+`helpers/`
—anterior al `refactor!: src layout`—. Eso resuelve la pregunta de qué commit
usar: **no hubo que elegirlo**, está materializado.

**Por qué importaba**: desde la campaña hay **247 commits** en `fugue`, varios
tocando MPS, el estimador y el perfilado. Correr con HEAD habría mezclado el
efecto del tope con 247 commits de cambios.

⚠️ **Hallazgo de reproducibilidad**: el CSV registra `torch_version`,
`cuda_version` y `nv_driver_version` **pero no el commit ni la versión de
`fugue`**. Que el entorno se haya podido recuperar fue por el tarball, no por el
registro. **Vale como observación para `J04-14`**, que pide separar qué se
implementó de qué se configuró.

#### El cambio: una guarda, no una edición

`core/executors/mps.py:65` fija el tope dentro del proceso hijo. El parche es
aditivo, de modo que **sin la variable el comportamiento es idéntico al de la
campaña**:

```python
-  os.environ["CUDA_MPS_ACTIVE_THREAD_PERCENTAGE"] = str(100 // eff_parallel)
+  if os.environ.get("FUGUE_NO_SM_CAP") != "1":
+      os.environ["CUDA_MPS_ACTIVE_THREAD_PERCENTAGE"] = str(100 // eff_parallel)
```

Respaldados antes de tocar nada: `mps.py`, `master_groups.csv` y
`master_individual.csv`, en `~/BACKUP_*`.

#### La corrida

`FUGUE_NO_SM_CAP=1`, E01, E06 y E12, `--exec mp`, **sin compilar**, una corrida
cada uno.

#### El criterio, fijado antes de correr

| exp | tope que tenía | $T$ con tope | banda $3\sigma$ |
| --- | --- | --- | --- |
| E01 | 33 % | 145,1 s | ±4,6 % |
| E06 | **6 %** | 44,9 s | ±2,7 % |
| E12 | 16 % | 164,8 s | ±2,9 % |

**Supera la banda** → la salvedad de MPS pasa de «cota inferior de holgura
desconocida» a **cota cuantificada**.
**Cae dentro en los tres** → se declara que un sondeo no detectó efecto por
encima de la variabilidad entre corridas, y el barrido queda como línea futura.

---

### R27 — Las seis corridas, resueltas una por una (2026-09-10)

#### 1 · `S1` — el tope de MPS · **se mide**

Confirmado. Ver el diseño y el criterio de $3\sigma$ en **R25**.

⚠️ **Ajuste sugerido de la selección**: E12 es HPO, donde MPS gana igual —no hay
nada que dar vuelta ahí—. **Cambiarlo por E11** cubriría la franja del 7 %, que
es donde hay tres celdas en riesgo. Quedaría **E01** (margen 1 %), **E11**
(margen 7 %), **E06** (tope extremo del 6 %). Mismo costo. **Pendiente de
confirmar.**

#### 2 · `J04-6` — el overhead de Ray · **se declara, con su procedencia real**

**Decidido: no se corre.** Y aparece la procedencia que el código no tenía:
**es un margen de seguridad, puesto porque empíricamente hubo OOM con Ray.**

Eso **es una procedencia legítima** y hay que escribirla. Buscado además en la
documentación de Ray: **no publica un valor por actor** —dice que el *raylet* es
«typically quite small» y no da cifras—, de modo que **no hay contra qué
citarlo**.

**Bajada**: «el reparto de Ray descuenta el *head* medido en cada corrida más un
margen por actor, fijado tras observar fallos por memoria en las primeras
pruebas». Deja de ser una constante sin origen y pasa a ser una decisión
declarada.

#### 3 · `J08-2` — el costo de compilar · ⚠️ **objeción muy debilitada**

**Corrección de mi propio análisis.** Leí §5.8 completa: **regresa el cociente
$T_{on}/T_{off}$ contra la duración y lee el punto de equilibrio de la posición
vertical de cada recta**. Los dos tiempos son medidos y el cruce sale de ellos.
La sección incluso se cuida del artefacto de usar la misma medición de los dos
lados, y lo explica.

Lo que dije antes —«el costo fijo nunca se cronometró»— **es impreciso**. Lo que
no se aísla es $C$ en segundos separado del ahorro por iteración; pero **la
tesina no reporta eso**: reporta **puntos de equilibrio**, que están bien
definidos y salen de datos medidos.

**Queda sólo una imprecisión de lenguaje**: `:1298-1300` llama al desplazamiento
vertical «el tamaño del costo fijo» y en rigor es el **punto de equilibrio** —
relacionados, pero no lo mismo. Una palabra.

**No se corre. La objeción baja de mayor a menor.**

#### 4 · `J08-12` — *streams* en E16 · **hipótesis declarada + línea futura**

**Decidido: no se corre.** La hipótesis del autor: **la diferencia viene de la
variedad de arquitecturas entre los modelos entrenados**, no sólo de la
ocupación. Se declara como tal y **queda como línea de estudio**.

#### 5 · `J08-13` — vmap × compile · **no se dice nada**

**Decidido: no se corre y no se declara.** Y el razonamiento cierra: una vez que
`J08-4` corrige §5.9 para reportar el aporte **marginal** —«compilar sobre la
ruta vectorizada cuesta un 11 %»—, **el texto no afirma nada sobre compilar sin
vectorizar**. Sin sobreafirmación no hace falta salvedad.

#### 6 · `J04-5` — Ray sobre MPS · **el autor tiene razón, pero hay una oración**

**Decidido: no se corre.** El argumento del autor es correcto: **son
comparaciones independientes, no incrementales** — nadie propuso Ray sobre MPS,
y §5.1 ya declara que contrasta despliegues completos «tal como cada una se
despliega en la práctica».

⚠️ **Pero hay exactamente una oración que sí atribuye al mecanismo**,
`experiments.tex:551`:

> «**Como mecanismo de concurrencia** Ray queda por detrás de MPS también acá»

Eso es lo que §5.1 dice que la comparación no aísla. **Ya está cubierto por
`J06-9`**: reformular como comparación entre despliegues. **Una oración, ninguna
corrida.**

---

### R26 — `J01-9` y `J01-17`, decididos

#### `J01-9` — **no se hace**

Pregunta del autor: «¿se suele hacer esto?». **No en este género.** Declarar
preguntas de investigación explícitas es convención de *papers* de sistemas y de
ingeniería de software empírica, no de una tesina de grado, cuya estructura
estándar es **objetivo general + objetivos específicos** — que es la que el
documento ya tiene.

⚠️ **Y el reclamo del jurado es más débil de lo que parecía**: decía que el
objetivo general no admite verificación, pero **los seis objetivos específicos
sí son verificables uno por uno** —diseñar el marco, definir experimentos y
métricas, desarrollar el Modelo Unificado, implementar las cuatro estrategias,
proponer el estimador, interpretar los resultados—. Ésos **son** el criterio de
cumplimiento.

**Decisión (2026-09-10): no se agregan preguntas de investigación.** Importar
una convención de otro género para contestar una objeción que los objetivos
específicos ya cubren sería peor que dejarlo como está.

#### `J01-17` — **se cambia el título**

**Decisión (2026-09-10)**: el título pasa de «entrenamiento **paralelo**» a
«entrenamientos **concurrentes**», y se revisan las ocurrencias de
«paralelismo» en el texto.

⚠️ **Pero NO es un barrido.** Hay **49 ocurrencias de «paralel\*»** en el
documento y **la mayoría son correctas**. Cambiarlas todas introduciría errores
técnicos.

**Sí se cambian** — donde «paralelo» nombra lo que hace la tesina:

- El **título**, en `preamble.tex:177`, y en `README.md` y `AGENTS.md` del repo
- `motivation.tex:21` — «otro entrenamiento en paralelo»
- `motivation.tex:37` — «cuántos trabajos caben en paralelo»
- `experiments.tex:842` — «cuántas configuraciones caben en paralelo»
- `prev_concepts.tex:225` — «entrenamiento paralelo» como ventaja del ensamble
- `prev_concepts.tex:242` — «naturalmente paralelizable»
- `conclusions.tex:262` — «naturalmente paralelizables»

**NO se tocan** — son uso técnico correcto:

- **SIMT y arquitectura**: `prev_concepts.tex:19`, `:22`, `:29`
- ***Workers* del DataLoader**: `prev_concepts.tex:126`
- **Paralelismo de datos y de modelos**: `prev_concepts.tex:143-145` — son los
  términos estándar y se refieren a otra cosa
- **Actores de Ray**: `prev_concepts.tex:395`
- **`vmap` y el compilador**: `prev_concepts.tex:191`
- **Brackets de HyperBand**: `prev_concepts.tex:280`
- **PipeDream**: `related.tex:218` — es un sistema de paralelismo de *pipeline*
- **Procesos cliente de MPS**: `experiments.tex:1807`

⚠️ **Caso aparte: «estimador de paralelismo».** Aparece unas diez veces
(`method.tex`, `objective.tex`, `struture.tex`, `introduction.tex`,
`conclusions.tex`) **y es el nombre de un componente**, con su contraparte en el
código (`estimate_max_parallel`). Renombrarlo a «estimador de concurrencia»
sería más preciso, pero **es un cambio con cola: texto + código + CSV**.
**Decisión pendiente** — se puede dejar como nombre propio sin contradicción.

---

### R25 — Decisión: no se corre nada más. Qué implica

**Decisión del autor (2026-09-10): la campaña no se reabre.** Las seis corridas
de **R22** quedan sin hacer. **Los arreglos de código sí se hacen**, porque son
correcciones y valen hacia adelante.

Lo que sigue es qué cuesta cada omisión: qué deja de poder afirmarse, qué hay
que escribir en su lugar, y qué puede preguntar un jurado.

---

#### ⚡ `S1` — *Smoke test* del tope de MPS · **decidido hacerlo, al final**

**Propuesta del autor (2026-09-10).** En vez de las 9 corridas de `J04-4`, un
sondeo corto: **una sola corrida por experimento sin el tope**, con el mismo
código con el que se corrió la campaña, y se compara.

**Se hace al final**, cuando todo lo demás esté resuelto. **Es la única
excepción a «no se corre nada más».**

##### El diseño

| exp | $K$ | tope actual | $T$ con tope | sd | Energía |
| --- | --- | --- | --- | --- | --- |
| **E01** | 3 | 33 % de SMs | 145,1 s | 2,2 | 9 030 J |
| **E06** | **15** | **6 % de SMs** | 44,9 s | 0,4 | 1 559 J |
| **E12** | 6 | 16 % de SMs | 164,8 s | 1,6 | 10 417 J |

MPS, sin compilar, **una corrida cada uno = 3 corridas**. Cubren el rango de
$k^*$: donde el tope es holgado (33 %), intermedio (16 %) y donde aprieta (6 %).

##### El criterio, declarado antes de correr

⚠️ **Esto es lo que hace que el sondeo sirva**: sin umbral previo, cualquier
resultado se puede leer como favorable.

Los tres tienen **CV ≤ 1,5 %** entre repeticiones, así que **una corrida
alcanza**. Umbral a $3\sigma$ de las corridas con tope:

| exp | banda de $3\sigma$ | se considera material si |
| --- | --- | --- |
| E01 | ±4,6 % | $\Delta > 4{,}6$ % |
| E06 | ±2,7 % | $\Delta > 2{,}7$ % |
| E12 | ±2,9 % | $\Delta > 2{,}9$ % |

##### Las dos salidas, decididas de antemano

**Si $\Delta$ supera la banda en alguno** → se reporta la diferencia, y la
salvedad de MPS pasa de «cota inferior de holgura desconocida» a **una cota
cuantificada**. Es el mejor resultado posible: convierte una debilidad en un
dato.

**Si $\Delta$ cae dentro de la banda en los tres** → se declara que el tope se
eligió por diseño —hace explícito el nivel de concurrencia— y que **un sondeo no
detectó efecto por encima de la variabilidad entre corridas**, dejando el
barrido completo como línea futura. **También cierra el punto**, y con evidencia
en vez de con una disculpa.

⚠️ **En los dos casos se declara que fue una corrida por celda y no tres.**

##### Por qué E06 es la que importa

Es donde el tope aprieta más (6 %) **y** donde el Modelo Unificado le saca la
mayor ventaja a MPS. Si el tope no explica nada ahí, no explica nada en ningún
lado.

---

#### `J04-4` — MPS sin tope · **la más costosa de omitir**

**Qué queda abierto.** Los resultados de MPS son una cota inferior **de holgura
desconocida**. Con $K=15$ el tope le deja el **6 % de los SMs** a cada cliente.

**La pregunta que no se puede contestar**: ¿el Modelo Unificado le gana a MPS en
E06 por su mecanismo, o porque MPS corrió con el 6 %?

**Qué hay que escribir**: la salvedad en los tres lugares de la **familia 2**
—§5.1, el veredicto de la tabla en conclusiones, y §3.7—. Y no sólo donde se
declara la limitación.

⚠️ **Un matiz a favor**: MPS **gana la mediana de tiempo y de energía con el
tope puesto**. Que gane con la mano atada es un argumento más fuerte, no más
débil. Conviene decirlo así.

**Severidad**: media-alta. Es la única omisión que deja una pregunta comparativa
sin respuesta.

---

#### `J08-2` — costo de compilación · **parcialmente recuperable sin correr**

**Qué queda abierto.** $C$ nunca se mide: §5.8 lo infiere de la ordenada de un
ajuste log-log cuya forma funcional contradice el modelo de costo fijo que se le
atribuye.

⚠️ **Pero los datos existentes lo acotan.** Con
$T_{\text{on}} = C + r\,T_{\text{off}}$, la diferencia observada es
$\Delta = C - (1-r)\,T_{\text{off}}$, de modo que **$\Delta$ es una cota
inferior de $C$**. Calculado sobre el CSV, en los experimentos más cortos:

| | $\Delta$ del secuencial |
| --- | --- |
| E07 | **+106 s** (2,01×) |
| E14 | +60 s |
| E09 | +54 s |
| E05 | +13 s |

**Qué hay que escribir**: que $C$ **se infiere y no se mide**, con el modelo
explícito; y agregar la cota inferior observada, que convierte «nunca se mide»
en «se acota con los datos del propio banco». **Es texto, no corrida.**

**Severidad**: media, y baja a **baja** si se agrega la cota.

---

#### `J08-13` — interacción vmap × compile

**Qué queda abierto.** La ablación no puede decir si el efecto de compilar
depende de haber vectorizado. En E06 compilar **cuesta 11 %** sobre la ruta
vectorizada; no se sabe si costaría lo mismo sin ella.

**Qué hay que escribir**: declarar que el árbol de ablación no identifica esa
interacción, porque no tiene la celda *Baseline*+*Compile*.

**Severidad**: baja. Es un refinamiento de la ablación, no una conclusión.

---

#### `J08-12` — fracción de espera de datos en E16

**Qué queda abierto.** La explicación de por qué los *streams* rinden en E17 y
no en E16 —«E17 opera al 88 % de utilización y E16 al 30 %»— **es un contraste
de dos experimentos sin mecanismo medido**.

**Qué hay que escribir**: presentarla como **hipótesis compatible con las cifras
de utilización**, no como mecanismo establecido. Y condicionar a esa medición el
juicio sobre el diseño original de UnifiedNN.

**Severidad**: baja-media. Afecta una conclusión de la ablación.

---

#### `J04-6` — overhead de Ray por actor

**Qué queda abierto.** `_RAY_WORKER_OVERHEAD_MB = 150` sigue **sin procedencia**,
y con $K=15$ descuenta **2250 de los ~2650 MB**: es el término que manda en los
grupos grandes.

**Qué hay que escribir**: que el reparto de Ray descuenta un *head* **medido en
vivo** más un término por actor **asumido**, y que ese segundo valor es una
estimación de ingeniería. Opcionalmente, buscar respaldo en la documentación de
Ray.

⚠️ **Impacto real acotado**: sólo **2 de 414 filas** tienen `max_parallel < K`, y
las dos son E06/Ray compilado. **Ningún resultado depende del valor exacto.**

**Severidad**: baja para los resultados, media para la reproducibilidad.

---

#### `J04-5` — Ray sobre MPS

**Qué queda abierto.** La comparación MPS-vs-Ray no aísla el orquestador.

**Qué hay que escribir**: nada nuevo — **ya está decidido en `J06-9`**:
reformular esas conclusiones como comparaciones entre **despliegues completos**,
que es como §5.1 las define desde el principio.

**Severidad**: baja. La declaración es honesta y la comparación sigue siendo
válida en sus términos.

---

#### Lo que ninguna omisión toca

**Ningún número publicado cambia.** Las seis corridas eran para **acotar
salvedades**, no para corregir resultados. Verificado a lo largo de todo el
análisis: las leyes de escala reproducen, los recuentos reproducen, las cifras
de la síntesis reproducen.

**Y el balance de severidad es**: una omisión media-alta (`J04-4`), una media que
baja a baja con la cota (`J08-2`), y cuatro bajas.

#### Consecuencia para `F2`

**F2** —persistir `_measured_head_mb` al CSV— era el compañero de `J04-6`. Sin
corridas, **la columna queda vacía para esta campaña**. Se mantiene igual como
corrección de código: es información que hoy se mide y se descarta, y vale para
quien use el banco después. **No afecta al documento.**

---

### R22 — Las seis corridas, especificadas

**Estado**: especificadas. **Requieren GPU y decisión del autor.**

Si se decide reabrir la campaña, esto es exactamente qué correr. Ordenadas por
**cuánto cierran dividido lo que cuestan**.

| | Qué correr | Costo | Qué cierra |
| --- | --- | --- | --- |
| **`J04-6`** | Instrumentar RSS del coordinador de Ray y de los hijos de MPS con `psutil`. **Un grupo representativo por estrategia**, no la campaña | **Minutos** | Valida o corrige `_RAY_WORKER_OVERHEAD_MB = 150`, **la constante sin procedencia que domina el reparto con $K$ grande**. Y habilita **F2** de paso |
| **`J08-2`** | Cronometrar la primera iteración —o hasta régimen estacionario— por estrategia y experimento | Instrumentación + una pasada | $C$ medido en vez de inferido de una ordenada. **Es la magnitud central de §5.8**, hoy nunca medida |
| **`J08-12`** | Un contador alrededor del `next()` del *loader* en E16; o correr E16 con los datos precargados en VRAM | Una corrida | Sostiene o descarta la explicación de por qué los *streams* rinden en E17 y no en E16 — hoy es un contraste de dos experimentos sin mecanismo medido |
| **`J04-4`** | MPS **sin** `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` en **E01** ($k^*$ chico), **E06** ($K=15$, donde el tope deja 6 % de SMs) y **E12** (HPO). Sin compilar, 3 repeticiones | **9 corridas** | Acota la salvedad que hoy aparece en tres lugares como «cota inferior». Con el resultado, deja de ser salvedad y pasa a ser número |
| **`J08-13`** | *Baseline* + *Compile* y *Baseline* + *Streams* en **E06** y **E15**, los dos extremos del efecto | 4 celdas × 2 rep | Identifica la interacción **vmap × compile**, que la ablación actual no puede separar |
| **`J04-5`** | «Ray sobre MPS» en un ensamble y un HPO | 2 celdas | Aísla el orquestador. Sin esto, MPS-vs-Ray compara despliegues completos — que es defendible, pero hay que decirlo en cada afirmación causal |

⚠️ **`J04-6` es el de mejor relación**: minutos de trabajo, cierra una constante
que hoy no tiene procedencia, y arrastra `F2`.

⚠️ **`J04-5` es el más prescindible**: la alternativa —declarar que se comparan
despliegues completos— ya está decidida en `J06-9` y es honesta.

---

### R21 — Los cinco estructurales del Capítulo 3: la única decisión de fondo que queda

**Estado**: analizados. **Requieren decisión del autor.**
**Toca**: `J03-O3`, `O4`, `O6`, `O7`, `O23`.

Son los únicos puntos de todo el banco que **exigen agregar texto**, y por eso
chocan de frente con la regla de «reemplazar antes que agregar». No hay forma de
resolverlos reformulando: lo que falta, falta.

#### Qué falta y quién lo necesita

| | Qué falta | Quién lo usa después |
| --- | --- | --- |
| `J03-O3` | §3.2 se llama «Entrenamiento de redes neuronales» y **no describe el entrenamiento**: sin bucle, sin autograd, sin `backward` | §4.5 (pérdida fusionada) y **el Lema A.1**, que es sobre gradientes |
| `J03-O4` | **La precisión mixta no aparece** en el Capítulo 3 | **15 de 17 experimentos la usan**, y la salvedad del escalador de `J10-O1` la presupone |
| `J03-O7` | **Ray Tune no se introduce**, siendo una de las cuatro estrategias comparadas | §3.6 (el ciclo pausa/*checkpoint* que ASHA necesita) y todo §5.3.2 |
| `J03-O6` | Ray no encaja en la dicotomía de §3.1, y el capítulo no lo resuelve | La comparación de cuatro estrategias del Capítulo 5 |
| `J03-O23` | Jerarquía de memoria, modos de cómputo, y qué es una pérdida fusionada antes de nombrarla | Parcial: los modos de cómputo **ya están en §5.1** |

#### Las tres opciones

**(a) Completos** — lo que piden los jurados: media página de autograd, un
párrafo de precisión mixta, una subsección de Ray Tune, dos párrafos en §3.1.
**≈ 2 páginas.**

**(b) Reducido a lo que el resto del documento necesita** *(mi recomendación)*:

- **autograd**, en tres o cuatro oraciones: el bucle, el grafo que el *forward*
  construye y el *backward* consume, y de ahí la retención de activaciones.
  Sin eso el Apéndice A no se apoya en nada.
- **precisión mixta**, un párrafo corto: qué queda en fp16, qué en fp32, y el
  escalador — que `J10-O1` necesita nombrar.
- **Ray Tune**, media subsección: `Trainable`, la relación *trial*↔actor, el
  límite de concurrencia y el ciclo de pausa/*checkpoint*.
- **`J03-O6`**, una oración cerrando §3.1: hay dos mecanismos de compartición
  del dispositivo y un tercer eje **ortogonal** de orquestación.
- **De `J03-O23`, sólo** la frase que define pérdida fusionada antes de usarla.
  **Se descarta** la jerarquía de memoria y el *roofline*: el Capítulo 5 no los
  usa, y los modos de cómputo ya están en §5.1.

**≈ 1 página**, y cubre todo lo que los capítulos posteriores realmente
presuponen.

**(c) Nada, y declararlo**: una oración al inicio del Capítulo 3 diciendo qué
conocimientos se dan por sabidos. **Barato, pero deja a §3.2 con un título que
no cumple y a Ray Tune sin presentar** — las dos cosas que un jurado pregunta.

---

### Triaje de los 145 abiertos

**Es mi criterio, revisable.** Sirve para decidir dónde poner el tiempo, no para
resolver nada: cada punto sigue pasando por sus cinco pasos cuando le toque.

| | Cuántos | Qué necesita |
| --- | --- | --- |
| **A. Ya cubierto** | 12 | Cerrarlos citando una `R` o una `F` ya decidida. **Trabajo nuevo: cero.** |
| **B. Familias** | 23 | Cinco temas, una decisión cada uno. Se cierran de a grupo. |
| **C. Tuyo** | 8 | Alcance o corrida. Ya identificados. |
| **D. Trivial** | 21 | Un número, una palabra, una cita. Se bajan sin verificar. |
| **E. Reformular** | 47 | Reescribir con criterio, sin verificar nada nuevo. |
| **F. Verificar** | 34 | Hay que ir al código, al CSV o a los papers antes de decidir. |

**Lo que realmente queda de trabajo mío son las 34 de F**, más el criterio de las
47 de E. Las otras 64 son mecánicas o ya están decididas.

#### A — Ya cubierto por una decisión tomada (12)

Se cierran por referencia, sin volver a analizarlos.

| Punto | Cubierto por |
| --- | --- |
| `J03-O11` CUDA Graphs «automáticas» | **R1** — el `mode` queda declarado |
| `J03-O13` amortización del *warm-up* | **R1** + `J04-1` |
| `J08-3` el mecanismo no explica al secuencial | **R1** + `J04-1` |
| `J09-9` el «hallazgo» de la tasa de amortización | **R1** + `J04-1` |
| `J05-7` AMP acopla los sub-modelos | **R8** — la cláusula del escalador |
| `J10-O6` mecanismo de congelamiento de A.6 | **R11** + **F7** |
| `J06-4` fila «Ray» de la Tabla 5.2 | **F1** |
| `J07-10` columna HPO de las Tablas 5.6–5.8 | **F1** + **R3** |
| `J07-11` $k^*$ no se reporta | **R4** — misma oración que X1 |
| `J07-16` barras de error sin definir | **F3** |
| `J09-12` entrada de Zico | **R13** |
| `J10-O12` bibliografía | **R13** — falta sólo revisar las URLs y la huérfana |

#### B — Familias: cinco temas, 23 puntos (23)

Cada familia es **una decisión** que cierra todos sus miembros.

1. **Leyes de escala $K^{\alpha}$** — `J06-5`, `J07-8`, `J08-5`.
   ¿Se reportan con IC, $R^2$ y $n$, se restringen a los tres pares
   controlados, o se retiran? Es el «resultado central declarado».
2. **Tope de SMs de MPS** — `J04-4`, `J03-O15`, `J06-10`, `J09-7`.
   Si no se corre el control, la salvedad hay que propagarla a los tres lugares
   que la necesitan.
3. **Contribución 3 y el hardware L4** — `J02-8`, `J09-3`, `J09-4`, `J09-13`.
   Todos caen con la reescritura del objetivo ya decidida en `J01-1`.
4. **El *loader* compartido como ventaja aparte** — **N4**, `J05-12`,
   `J06-15`, `J08-14`, `J09-8`.
   Es el confundido más serio del banco. Una decisión: declararlo como fuente
   distinta de la fusión, o medirlo.
5. **Ray sin preempción / limitaciones mal descritas** — `J02-4`, `J02-5`,
   `J02-6`, `J02-7`, `J02-9`, `J02-10`, `J02-11`.
   Todo el Capítulo 2 después de HFTA: los puentes hacia Zico y Salus, y las
   cifras de MISO y HFTA. Se hacen en un solo pase por `related.tex`.

#### C — Tuyo (8)

**Corrida**: `J04-4`, `J04-5`, `J04-6`, `J08-2`, `J08-12`, `J08-13`.
**Alcance**: `J01-9` *(declarar preguntas de investigación)*, `J01-17` *(el título)*.

#### D — Trivial: un número, una palabra, una cita (21)

`J01-10` `J01-11` `J01-12` `J01-18` `J02-12` `J02-13` `J02-14` `J02-16`
`J04-9` `J04-11` `J06-6` `J06-11` `J06-13` `J07-14` `J07-20` `J08-16`
`J08-18` `J09-11` `J10-O7` `J10-O9` `N3`

#### E — Reformular, sin verificar (47)

El grueso. Todo `J01-*` del Resumen y la Introducción, los puentes de
`related.tex`, las imprecisiones de `prev_concepts.tex` que ya sabemos cómo
corregir, y los enunciados de §5.10–§5.11.

#### F — Verificar antes de decidir (34)

**Acá está el trabajo real que queda.** Los que exigen ir al código, al CSV o a
los papers:

- **Contra el CSV**: `J06-3` *(denominador del speedup)*, `J06-7` *(E05/E04)*,
  `J06-12` *(E03)*, `J07-5` *(medias vs medianas)*, `J07-6` *(subconjuntos)*,
  `J07-17`, `J08-4` *(marginal vs acumulado)*, `J08-7`, `J08-11`, `J08-16`.
- **Contra el código**: `J03-O5` *(VRAM de ResNet-50)*, `J03-O9`, `J03-O10`,
  `J03-O12`, `J03-O16` *(DCGM)*, `J03-O19`, `J04-7` *(asimetría MPS/Ray)`*,
  `J05-4`, `J05-9`, `J05-10` *($T_{group}$)*, `J05-11`, `J05-18`, `J07-12`,
  `J07-19` *(semillas)*.
- **Contra los papers**: `J02-15`, `J02-17`, `J05-13`, `J05-15`, `J10-O11`.
- **Matemática del apéndice**: `J10-O3`, `J10-O5`, `J10-O8`.
- **Figuras**: `J07-7` *(Fig. 5.18)*, `J08-17`.
- **Estructura de capítulo**: `J03-O3`, `J03-O4`, `J03-O6`, `J03-O7`, `J03-O23`.

---

### Los borradores

Redactados contra el texto actual. **No se bajan hasta la fase 3.**

#### Bucket E — Capítulos 5, 6 y apéndice (15 puntos)

**[+f] `J06-8`** — §5.1. Declarar el orden de ejecución de las corridas, el
estado del reloj y la persistencia, y el protocolo de calentamiento. **Si el
orden fue agrupado por estrategia, decirlo y listarlo como amenaza a la
validez** — es más defendible que el silencio.

**[R] `J06-9`** — §5.3. Reescribir las conclusiones MPS-vs-Ray como
comparaciones **entre despliegues completos**, que es como §5.1 las define. *(La
alternativa —correr Ray sobre MPS— es `J04-5`, que queda fuera.)*

**[R] `J06-14`** — huecos menores de presentación del capítulo.

**[R] `J07-13`** — §5.6. «es ahí donde la ganancia se agota» es **exactamente la
inferencia que la propia sección prohíbe**: la utilización NVML es temporal.
Reemplazar por «**en los grandes la ocupación temporal ya no deja ver el margen
restante**», que es lo que la métrica permite decir.

**[R] `J07-18`** — §5.7. Reformular la causa del no-determinismo como
«**selección no determinista de algoritmos de convolución y reducciones con
atómicas**»; y donde se afirma igualdad de pesos, decir «indistinguibles en las
métricas registradas».

**[R] `J08-8`** — §5.11. Los cuatro regímenes **no son una partición**: E13 y
E15 caen en dos con recomendaciones opuestas. Ordenarlos por prioridad, definir
los umbrales con cifras —parámetros o FLOPs, un $K$ mínimo, y la duración
estimada frente al punto de equilibrio de §5.8— e **incorporar la decisión de
compilar como paso de la guía**, no como condición previa.

**[R] `J08-9`** — §5.11, `:1854-1856`. **El régimen se refuta a sí mismo tres
oraciones después**: se titula «modelos grandes» y el texto concluye que «el
criterio de elección no es el tamaño del modelo sino el producto entre tamaño y
$K$». **Renombrar el régimen por su criterio real.**

**[R] `J08-10`** — §5.11, p. 92. Dos afirmaciones técnicas incorrectas y
mutuamente contradictorias sobre MPS: **MPS existe desde Kepler**, no requiere
Volta; lo que Volta+ agrega es aislamiento de espacios de direcciones, 48
clientes y **contención de fallos**. Reescribir el argumento con la semántica
del hardware usado — degrada la objeción contra MPS pero no la elimina: **el
servidor sigue siendo punto único de falla**.

**[+f] `J08-15`** — §5.10. La proyección de «veinticuatro grupos» ignora el
recurso que el propio capítulo declara limitante. Acotarla con el presupuesto
de *workers* y de RAM del anfitrión, o decir bajo qué supuesto de proceso único
vale.

**[R] `J09-2`** — `conclusions.tex`, trabajo futuro. **La poda propuesta no
ahorra trabajo con el mecanismo que invoca**: §5.9 dice que los sub-modelos
enmascarados siguen ejecutando *forward* y *backward*. Reformular como el
problema abierto que es —«cómo dar de baja configuraciones sin invalidar el
grafo capturado»— con las dos vías: recompactar el *bucket* sólo en los *rungs*
y pagar una recaptura, o mantener la máscara y aceptar que la ganancia sea de
calidad de búsqueda y no de tiempo. Y **sustituir «multiplicativa»** por el
balance real contra el $K^{0.54}$.

**[+f] `J09-5`** — `conclusions.tex`. Dos afirmaciones que valen **sólo sin
compilar**: «MPS es la más robusta» y «su pico de memoria no crece con $K$».
Agregar la condición en las dos: compilando, MPS puede perder contra el
secuencial (mínimo 0,51) y el Unificado pasa de 1,06 a 1,49 de mediana en VRAM.

**[+f] `J09-6`** — `conclusions.tex:95`. La ventaja de Ray en HPO se reporta
tres veces **sin su costo en calidad**, y en la misma página se afirma que
ninguna estrategia degrada el entrenamiento. Agregar «**con un costo de entre 3
y 7 puntos de *accuracy* cuando el espacio tiene seis configuraciones**», y
acotar el alcance de la contribución 2 a las estrategias **de concurrencia**.

**[R] `J09-10`** — `conclusions.tex`, trabajo futuro. Afirmación técnica
incorrecta: **`ncu` serializa los lanzamientos y por eso no sirve para
*wall-clock*; DCGM expone SM active y occupancy por muestreo sin serializar**, a
costa de resolución más gruesa. Y **convertirlo en parte del plan** en vez de en
un impedimento *(va con `J03-O16`)*.

**[+f] `J09-15`** — marcar el estatus epistémico de dos afirmaciones: la primera
como hipótesis explícita, y en la segunda decir qué se mediría primero.

**[R] `J10-O10`** — apéndice. Usar $\mathit{BS}$ o $B$ de forma consistente con
el Capítulo 4, renombrar el primer momento de Adam, definir $C$, y **copiar
literalmente** la clave de homogeneidad de §4.5 en A.2 en lugar de reescribirla
*(va con `J05-14`)*.

#### Bucket E — Capítulo 4 (10 puntos)

**[R] `J04-8`** — `method.tex:53`. **Mecanismo equivocado, verificado en el
código**: `empty_cache()` se llama en `unified.py` y `ray.py` pero **no en el
secuencial**, así que entre *jobs* no se «libera y realoja» nada — el *allocator*
retiene. Lo que sí ocurre lo describe `seq.py:38-45`, y **lo cuantifica**:
cargar el *dataset*, construir el modelo y desarmar el anterior, **48 s de 493 s
en la mediana**.

> …y el acelerador queda ocioso durante las transiciones entre *jobs*
> ~~mientras el *framework* libera y realoja recursos CUDA~~ **mientras se carga
> el *dataset* del siguiente, se construye su modelo y se desarma el anterior**.

**[R] `J04-10`** — §4.3. Bajo MPS **no hay cuota de VRAM por cliente**:
reformular como «*pool* compartido sin partición», y mencionar
`CUDA_MPS_PINNED_DEVICE_MEM_LIMIT` como la alternativa **no adoptada** y por
qué.

**[R] `J04-13`** — §4.1, dos frases. La ortogonalidad —«cualquier tipo de carga
puede combinarse con cualquier estrategia»— la desmiente el propio capítulo: el
Modelo Unificado exige homogeneidad estructural para vectorizar, y la carga
heterogénea sólo corre bajo él. **Matizar.** Y mover a §4.1 la salvedad de que
utilización y VRAM **sólo son interpretables a nivel de grupo** bajo las
estrategias multiproceso, que hoy aparece recién en §5.1.

**[+f] `J04-14`** — §4.1, párrafo de cierre. Enumerar qué se **implementó** —el
*framework*, el estimador, los cuatro ejecutores, el Modelo Unificado— frente a
qué se **configuró** —MPS, Ray Tune y sus planificadores—. Y reformular la frase
de p. 36 como «ninguna de las otras tres, **tal como se implementaron en este
trabajo**, ofrece un equivalente».

**[+f] `J05-5`** — §4.5. **Va con `J10-O5`**: el apéndice extiende la Prop. A.4 a
etiquetas apiladas, y §4.5 declara **cuál de las dos rutas toma cada carga**.
Más una cláusula que hoy vive escondida en una subordinada de la p. 44: en
validación cruzada **el *loader* no se comparte**, porque cada pliegue entrena
sobre su partición.

**[R] `J05-6`** — `:628`, `:638`, el epígrafe de la Fig. 4.4 y la Tabla 4.1.
«un único *kernel* batched» → «**un único *dispatch* por operación en lugar de
$K$**». La ec. (4.2) y el diagrama quedan como están; **lo que se corrige es la
prosa**, y el propio texto ya se contradice 150 líneas después.

**[R] `J05-8`** — §4.6, `:1199-1200`. **$\alpha$ verificado en el código: 0,95**
(`ram_safety` y `vram_safety`). Darlo, dar la fórmula de la tercera restricción,
cambiar «restricciones independientes» por «**acopladas por $w$**», y presentar
$(k^*,w^*)$ **como la política heurística que es**, con el motivo de esa
prioridad.

**[R] `J05-14`** — notación. Renombrar el momento de BatchNorm a $\rho$ para que
no colisione con el *minibatch*; definir $B$ antes de la ec. (4.2); unificar el
símbolo del tamaño de lote entre cuerpo y apéndice *(va con `J10-O10`)*.

**[R] `J05-16`** — §4.5. Separar el esquema general de precisión mixta
(Micikevicius) de su realización en PyTorch, y decir cuál se usa.

**[R] `J05-17`** — dos afirmaciones circulares: (a) reformular como «`vmap` no
aplica, **por construcción**»; (b) en p. 46, remitir a §5.2, que ya hizo el
trabajo.

#### Bucket E — Capítulo 3 (7 puntos)

**[R] `J03-O8`** — `:277`. **Verificado que la fórmula está mal**: con $n=10$ y
$\eta=3$ el texto elimina $\lfloor(1-1/3)\cdot10\rfloor = 6$ y la regla estándar
—conservar $\lfloor n/\eta \rfloor = 3$— elimina 7. Difieren siempre que $n$ no
sea divisible por $\eta$:

> Al finalizar cada *rung*, ~~se eliminan los $\lfloor (1-1/\eta)\cdot n \rfloor$
> *trials* con peor rendimiento y el resto avanza~~ **sobreviven los
> $\lfloor n_i/\eta \rfloor$ mejores de los $n_i$ *trials* del *rung* $i$ y el
> resto se elimina**…

Y `:279-280`: «corre múltiples brackets **en paralelo**» → «**de forma
secuencial sobre $s$, aunque las implementaciones los paralelizan**».

**[R] `J03-O14`** — `:351-352`. **Verificado**: suma $40+40=80$ % de
«utilización agregada», que es espacial, treinta páginas después de que §3.1
fije esa palabra como temporal:

> …si el cliente A ocupa el 40 % de los SMs y el cliente B otro 40 %, ambos
> ejecutan al mismo tiempo ~~, alcanzando un 80 % de utilización agregada~~
> **y entre los dos ocupan el 80 % de los multiprocesadores**.

**[R] `J03-O17`** — `:238`. **Contradicción interna verificada**: la lista de
hiperparámetros incluye «arquitectura», y §3.5 clasifica la HPO como homogénea
porque «todos los *jobs* entrenan el mismo modelo». Acotar el espacio:

> …la mejor combinación de hiperparámetros ~~(tasa de aprendizaje, tamaño de
> *minibatch*, arquitectura, etc.)~~ **que no alteran la estructura de
> parámetros —tasa de aprendizaje, semilla, *weight decay*, tamaño de
> *minibatch*—**…

**y agregar** que variar la arquitectura convierte a la HPO en carga
heterogénea, que es el caso de §3.9 y §4.5 con *buckets*.

**[R] `J03-O20`** — `:26-34`. Dos correcciones a la definición de ocupación:

> La *ocupación* de un SM mide la proporción de *warps* ~~activos respecto del
> máximo teórico del dispositivo~~ **residentes respecto del máximo de *warps*
> residentes por SM, límite que fijan los registros y la memoria compartida que
> consume cada bloque**…

Y **el segundo ejemplo no se sostiene**: «alta ocupación y baja utilización si
hay muchos períodos de espera de datos» — durante la espera no hay *kernels*, de
modo que no hay ocupación que medir. La ocupación se mide **condicionada a
ejecución**.

**[+f] `J03-O18`** — §3.6. Separar `search_alg` de `scheduler`, que el capítulo
mezcla bajo «planificador», y decir cuál usó la campaña. Una línea sobre BOHB y
PBT, aunque sea para descartarlos.

**[+f] `J03-O21`** — §3.1. Falta lo que §4.5 necesita: sincronización por
eventos y la limitación del hilo de lanzamiento único. Definir *stream* **una
sola vez** y unificar el término con la documentación citada.

**[R] `J03-O22`** — menores acumuladas. La principal: `:452` dice
«matemáticamente equivalente a las $K$ operaciones individuales», cierto en
aritmética exacta y **no en punto flotante** — el orden de reducción cambia. Va
con `J10-O3`, que agrega ese bloque a la Tabla A.1.

#### Bucket E — Capítulo 1 y Resumen (10 puntos)

**[R] `J01-3`** — `abstract.tex:30-34`. La condición de victoria, con su celda:

> ~~Para cargas homogéneas de modelos pequeños el Modelo Unificado es netamente
> superior, con hasta $5.8\times$ de aceleración y una sexta parte de la
> energía~~ **En cargas homogéneas que agrupan muchos sub-modelos pequeños de la
> misma arquitectura el Modelo Unificado domina —hasta $5.8\times$ de
> aceleración y una sexta parte de la energía en el caso más favorable del
> banco, quince MLP en un mismo grupo—**; con pocos modelos o modelos grandes su
> ventaja desaparece y puede resultar más lento que el *baseline*.

**[R] `J01-4`** — `abstract.tex:16-17` e `introduction.tex:56-59`. **Mismo
criterio que la familia 3**: la campaña comparativa es de T4; la L4 aparece en
la ablación y en las cargas de referencia.

**[+f] `J01-5`** — `introduction.tex:60`. «condiciones estrictamente
controladas» contradice a §5.1, que corre MPS en *exclusive process* y el resto
en *default*. La aclaración **ya existe en §5.1**; acá basta remitir:

> Cuatro estrategias se comparan bajo condiciones controladas **—cada una en el
> modo de cómputo con el que se despliega en la práctica, según detalla
> §5.1—**…

**[R] `J01-6`** — `introduction.tex`, contribución 2. Alinear con el reencuadre
de `J07-3`:

> …y verifica además que ~~ninguna estrategia altere lo que el modelo
> aprende~~ **ninguna estrategia degrade de forma medible lo que el modelo
> aprende en las que entrenan todas las configuraciones hasta el final**,
> contrastando *accuracy* y pérdida contra el ruido propio del *baseline*…

**[R] `J01-7`** — `introduction.tex:41-44`. Separa las dos familias en la misma
oración, y **refuerza la contribución** en vez de diluirla:

> …hasta esquemas que fusionan varios modelos dentro de un mismo contexto de
> ejecución ~~—como HFTA o UnifiedNN— para compartir el *kernel* de cómputo
> entre entrenamientos concurrentes~~ **: HFTA fusiona los operadores de los
> $K$ modelos, y UnifiedNN comparte el contexto CUDA y el *allocator* sin
> fusionarlos**.

**[+f] `J01-8`** — `introduction.tex:12-15`. ⚠️ **La mitad ya está**: el texto
**sí** dice «un único nodo». Faltan dos cláusulas:

> …el 80 % de los trabajos que usan GPU solicita un único nodo … **—el paso de
> un nodo a un dispositivo individual es un supuesto de este trabajo, no una
> consecuencia de ese relevamiento—**… y sobre el margen de VRAM, **«medido
> sobre aceleradores de mayor capacidad que la T4 de esta campaña»**.

**[R] `J01-13`** — `abstract.tex:37-39`. Un solo experimento no es «cargas»:

> …los *streams* CUDA aportan únicamente en ~~cargas heterogéneas que ocupan la
> GPU sin llenarla~~ **una de las dos cargas heterogéneas evaluadas, la que
> ocupa la GPU sin llenarla** ($1.47\times$ y un 33 % menos de energía)…

**[R] `J01-14`** *(⛓️ **F1**)* — `abstract.tex:25-28`. Dar la media geométrica
junto al máximo y aclarar el régimen de compilación de cada cifra. **Y agregar
una oración sobre `torch.compile`**, que hoy está ausente del Resumen pese a ser
contribución declarada. **Los números salen de las tablas resumen: esperar al
render.**

**[R] `J01-15`** — `struture.tex`. **Verificado, las dos partes fallan**:
- El orden anunciado de Preliminares no es el real: MPS va segundo en la lista y
  es §3.7; la carga de datos va séptima y es §3.3. **Reordenar la enumeración
  para que siga al capítulo.**
- La descripción del Capítulo 5 omite **la invariancia de la calidad (§5.7), el
  estudio de `torch.compile` (§5.8) y la guía de selección (§5.11)**. Y
  «la reproducción del Modelo Unificado» debe decir «la medición», por la
  familia 3.

**[+f] `J01-16`** — preliminares del documento: `\listoffigures` y
`\listoftables` después del índice, `\addcontentsline` para Resumen y
Agradecimientos, fecha en la portada, y las tildes señaladas. ⚠️ **Es
maquetación**: va al final de todo, con la compilación de una sola pasada.

#### Familia 2 — el tope de SMs de MPS (4 puntos)

⚠️ **La tesina ya lo declara, y muy bien.** `method.tex:127-137` dice que es
tope y no reserva, que la capacidad no usada **no se redistribuye**, que se
estrecha al crecer $k^*$ —«con los quince de E06 dispone apenas del 6 %»— y que
por eso los resultados de MPS son **una cota inferior**. `conclusions.tex:106-113`
lo repite en limitaciones.

**El problema es de ubicación, no de honestidad**: no aparece en ninguno de los
dos lugares donde el lector compara. Tres cláusulas, ningún párrafo:

**[+f] `J06-10`** — `experiments.tex` §5.1, en «Modo de cómputo del
dispositivo», que ya describe la asimetría entre estrategias:

> …MPS con el *daemon* activo y la GPU en modo *exclusive process* **, y cada
> cliente con un tope de $\lfloor 100/k^* \rfloor$ por ciento de los
> multiprocesadores en lugar de la configuración por omisión, que no impone
> ninguno (§4.3)**; Ray y el Modelo Unificado en modo *default* y sin MPS.

**[+f] `J09-7`** — `conclusions.tex:24-26`, donde se emite el veredicto de la
tabla. Hoy la salvedad vive setenta líneas más abajo:

> MPS resulta la opción más robusta —gana la mediana de tiempo y la de energía,
> y es la que menos varía entre experimentos **, y lo hace con el tope de
> multiprocesadores puesto**—…

**[+f] `J03-O15`** — §3.7. **No repetir la semántica**: `method.tex:127-129` ya
la explica. Remitir:

> …`CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` **fija un tope por cliente, no una
> reserva; §4.3 detalla la diferencia y el valor que adopta esta
> implementación**.

⚠️ **`J04-4` queda sin cerrar**: pedía correr MPS sin tope en tres experimentos
para acotar el costo. Con la campaña cerrada, no se corre — pero entonces la
salvedad **tiene que estar en los tres lugares de arriba**, que es justamente lo
que la vuelve defendible.

#### Familia 4 — el *pipeline* de datos compartido (5 puntos)

**El confundido más serio del banco**, y el diagnóstico es preciso:

`method.tex:464-468` enumera **tres** razones por las que el Modelo Unificado es
rápido —sin conmutaciones de contexto del *driver*, *pool* de VRAM sin
fragmentar, operadores despachados por lotes— y **el *pipeline* de datos
compartido no está en la lista**.

Pero `experiments.tex:470` lo trata como **decisivo**: «Acá el ahorro del
*loader* no está disponible … y con él **se va la ventaja del Modelo
Unificado**».

O sea: el capítulo que explica el mecanismo no lo nombra, y el que lo mide dice
que es lo que decide. **Y la ablación no puede separarlos**, porque el *loader*
compartido está activo también en la *Baseline* del árbol.

**[+f] `N4` · `J05-12`** — `method.tex:464-468`, cuarto término de la
enumeración que ya existe:

> …el *pool* de VRAM se comparte sin fragmentación por proceso, **los
> sub-modelos que consumen la misma partición comparten además un único
> *pipeline* de carga de datos** y, cuando los *jobs* son estructuralmente
> homogéneos, los $K$ operadores equivalentes se despachan como un único
> operador por lotes.

**[+f] `N4`** — `experiments.tex` §5.1, el reparto de *workers*. Es lo que
cuantifica la asimetría *(borrador ya escrito arriba, en la sección §5.1)*.

**[+f] `J08-14`** — §5.11, donde la guía atribuye todo a la fusión. Una
cláusula: **la partición entre contexto compartido, *loader* compartido y
vectorización no está medida**.

**[+f] `J06-15`** — §5.3.1. Acotar: en ensamble el ahorro del *loader* cambia la
correlación entre miembros, y **eso se paga en §5.7, no en §5.3** *(va con el
puntero de `J07-4`)*.

**[R] `J09-8`** — `conclusions.tex`. La oración de apertura sobre el mecanismo
de la fusión omite la condición que lo hace o lo deshace. Agregarla: **«…y a que
los sub-modelos consuman la misma partición, sin lo cual el *loader* se replica
y la ventaja se pierde»**.

#### Bucket D — las 17 mecánicas

Un número, una palabra o una cita. Todas verificadas donde había algo que
verificar.

| Punto | Dónde | El cambio |
| --- | --- | --- |
| `J01-10` | `introduction.tex` | «un banco de 17 experimentos» → «…**15 de los cuales admiten comparación contra un *baseline* secuencial y 2 —las cargas heterogéneas de referencia— sirven al estudio de ablación**» |
| `J01-11` | `introduction.tex` | «lo separa … por un factor de cinco» → «**lo separa de las otras dos estrategias concurrentes por casi cinco, y del *baseline* secuencial por casi cuatro**» |
| `J01-12` | `introduction.tex` | Adoptar la formulación que `related.tex:201-213` **ya tiene bien** |
| `J01-18` | `introduction.tex` | Cita duplicada en la misma oración: dejar una |
| `J02-16` | `related.tex` | «no existe» → «**no encontramos trabajos que…**» |
| `J04-9` | `method.tex` §4.2 | «límite inferior de rendimiento» → «**punto de referencia**». Es falso según los propios resultados: la concurrencia puede quedar por debajo |
| `J04-11` | `method.tex` §4.3 | Alinear con §3.7: acotar el aislamiento de fallos a **los irrecuperables del dispositivo** |
| `J06-6` | `experiments.tex:128` | **Error de hecho**: sacar E08/E10 de la lista de pares que «difieren únicamente en $K$» — están sobre CIFAR-100 y CIFAR-10 |
| `J06-11` | `experiments.tex` §5.2 | El «factorial completo de $4\times2\times15$» no es completo. **Desglose verificado de las 504**: seq 90 · MPS 90 · Ray 66 sin planificador + 96 con · Unificado 162 |
| `J06-13` | `experiments.tex:538` | «entre un 20 y un 30 %» → «**entre un 18 y un 30 %**». **Verificado**: E12 da 29,5 % y E15 **18,5 %** — el propio ejemplo del texto cae fuera del rango que enuncia |
| `J07-14` | `experiments.tex` §5.5 | «el doble de configuraciones» contradice la ley de escala de la misma sección: derivarlo del exponente o **decir que es una cota grosera** |
| `J07-20` | `experiments.tex` | «los tensores del *dataset*» o «los datos residentes» |
| `J08-18` | `experiments.tex` §5.10 | Referente invertido: «**en contra de las otras dos**» o nombrarlas |
| `J09-11` | `conclusions.tex` | «80 % de solapamiento entre pliegues» → «**con cinco pliegues cada muestra pertenece al conjunto de entrenamiento de cuatro de ellos, de manera que atraviesa el *pipeline* de transformación cuatro veces por época**» |
| `J10-O7` | `appendix.tex` A.6 | «nueve pasos adicionales con el último gradiente» → «**nueve pasos del tamaño del último paso**», y agregar que en régimen estacionario equivale a $\approx\mu/(1-\mu)^2\approx 90$ pasos de gradiente. **Refuerza el argumento, no lo debilita** |
| `J10-O9` | `appendix.tex` A.9 | Reemplazar la cota por el **valor exacto**, verificado: en E01 con $B=128$ y $N=50\,000$ se descartan **80 muestras = 0,16 %**, contra la cota de 0,25 % |
| `N3` | `abstract.tex:18` | *throughput* agregado → «**(informativo en búsqueda de hiperparámetros)**», o sacarlo del listado principal |

⚠️ **Cuatro salieron de este bucket**: `J02-12` (MISO), `J02-13` (UnifiedNN),
`J02-14` (MLPerf Power) y `J08-16` (numéricos sueltos) **no son mecánicas** —
hay que verificar contra los papers o las tablas antes de escribir, y no
corresponde copiar las cifras del jurado como si estuvieran confirmadas. **Pasan
a F.**

#### Familia 5 — `related.tex` después de HFTA (7 puntos)

Un solo pase por el archivo. Los de Salus y Zico ya vienen verificados de
**R13**.

**[R] `J02-11`** — `:176-180`. **Cifra verificada contra el paper**, y hay dos
problemas:

> …Evaluado sobre seis arquitecturas de aprendizaje profundo en GPUs y TPUs,
> HFTA reporta aceleraciones de hasta ~~$15.1\times$ respecto de la ejecución
> secuencial de cada *job* en el mismo acelerador~~ **$15.13\times$ en TPU
> frente a la práctica estándar de un acelerador por *job*, y sobre GPU permite
> alojar entre $1.50\times$ y $7.57\times$ más trabajos en el mismo dispositivo
> que MPS**.

El $15.1\times$ es **una cifra de TPU** presentada sin ese calificativo en una
sección sobre GPUs, y el *baseline* real es «un acelerador por *job*», no la
ejecución secuencial. **Y falta el número que importa acá**: el que compara
contra MPS sobre el mismo dispositivo.
⚠️ El jurado citó «1,25×–4,72× frente a MPS» y la fuente que consulté dice
**1,50×–7,57× más trabajos alojados**. Son métricas distintas —*speedup* contra
trabajos que entran— y **no pude adjudicar cuál corresponde sin el PDF**.
Verificar antes de escribir.

**[R] `J02-1`** — `:180-185`. ⚠️ **El jurado citó mal.** El texto dice «excluye
escenarios de validación cruzada **con distintas arquitecturas**», con un
calificador que la objeción omitió. Pero el reparo de fondo se sostiene: **la
validación cruzada de esta tesina (E07–E11) es homogénea** —misma arquitectura,
distintos pliegues—, así que esa exclusión **no cubre el caso propio**. Hay que
reescribir el descarte con el argumento de `method.tex:471-481`, y declarar que
es de ingeniería y no reemplaza a una medición.

**[R] `J02-7`** — `:152-156`. «MPS y Ray … no pueden interrumpir un *job* en
curso» contradice a §3.6, donde ASHA sí pausa:

> …no ven las reservas de memoria del *framework*, ~~no pueden interrumpir un
> *job* en curso~~ **no pueden preemptar en el límite de una iteración —la
> granularidad de Ray Tune es el *checkpoint* de época—** ni conocen la
> estructura interna del modelo…

**[R] `J02-4`** — `:114-117`. La frase excluye a la propia contribución:

> …esta tesina evalúa ~~exclusivamente mecanismos disponibles en producción
> (MPS, Ray Tune)~~ **estrategias que operan en la capa de aplicación** sin
> modificar el *stack* CUDA ni el *framework* PyTorch.

La distinción correcta frente a Salus y Zico no es «producción contra
investigación» sino **capa de aplicación contra *runtime* sustituido** — y así
el Modelo Unificado queda adentro, que es donde está.

**[R] `J02-5`** — el puente hacia Zico. Hoy transfiere un mecanismo que la
fusión **no** usa: Zico explota el desfasaje temporal entre *jobs*, y la fusión
los sincroniza. Reescribir en la dirección opuesta: el contexto unificado ahorra
memoria por otra vía —contexto y *buffers* residentes una sola vez
(`method.tex:503-507`)— y **renuncia deliberadamente** al desfasaje que Zico
explota.

**[R] `J02-6`** — el puente desde Salus. Decir que el contexto unificado hace
innecesaria la *memory sharing* de Salus —el asignador es uno solo— pero **no**
aporta el *fast job switching*, y que la rama *compile* renuncia a la preempción
por diseño.

**[+f] `J02-9`** — `:230`. La limitación no-preemptiva de UnifiedNN está mal
resumida. Remitir a §4.5 en vez de reescribirla: ahí está bien (granularidad de
época, sin *streams*, copia completa del modelo en cada finalización).

**[R] `J02-10`** — §2.4, `:277-279`. **Zeus verificado**: *«Zeus: Understanding
and Optimizing GPU Energy Consumption of DNN Training»*, You, Chung y Chowdhury,
**NSDI'23**, mejora la eficiencia energética entre 15,3 % y 75,8 % ajustando
tamaño de lote y límite de potencia. Es el antecedente más próximo en el eje
energético y no está citado:

> …~~En la literatura, la mayoría de los trabajos de compartición de GPU omiten
> el análisis energético o lo reportan solo como potencia media~~ **Zeus
> optimiza la energía de *un* entrenamiento ajustando tamaño de lote y límite de
> potencia; entre los trabajos de compartición revisados en §2.1–§2.3, en
> cambio, el análisis energético se omite o se reporta sólo como potencia
> media**; esta tesina lo trata como métrica primaria comparable entre
> estrategias **de concurrencia**.

Requiere entrada nueva en el `.bib`.
[Fuente](https://www.usenix.org/conference/nsdi23/presentation/you).

#### Familia 3 — la contribución 3 y el hardware L4

Los cuatro caen de la reescritura decidida en `J01-1`. **Todos son reemplazos.**

**[R] `J01-1`** — `objective.tex`, tercer objetivo específico. Se cambia la
promesa por lo que el trabajo hace:

> Desarrollar el *Modelo Unificado* a partir del enfoque descrito por
> UnifiedNN —cuyo código no fue publicado—, ~~reproducir de forma independiente
> los resultados reportados por sus autores sobre hardware equivalente~~
> **medir su comportamiento sobre las cargas de referencia de sus autores**,
> evaluarlo de forma comparativa frente al resto de las estrategias y analizar
> mediante una ablación el aporte de sus componentes individuales.

**[R] `J02-8`** — `related.tex:235-240`. Separa las dos afirmaciones que hoy
contradicen al Capítulo 5:

> …y lo evalúa sobre ~~hardware de nube equivalente al del trabajo original~~
> **el hardware de nube más próximo al del trabajo original**: una GPU NVIDIA
> L4, que comparte la arquitectura Ada Lovelace y la capacidad de VRAM con la
> RTX 4090 allí utilizada **, con cerca de un tercio de su cómputo y de su ancho
> de banda**. ~~La comparación se hace directamente contra MPS y Ray bajo las
> mismas cargas de trabajo, extendiéndola a *workloads* homogéneos además de las
> dos configuraciones heterogéneas descritas por sus autores.~~
> **La comparación contra MPS y Ray se hace sobre las cargas homogéneas en T4;
> las dos configuraciones heterogéneas de sus autores se usan en la ablación.**

*(L4: ~30 TFLOPS y 300 GB/s. RTX 4090: ~83 TFLOPS y 1008 GB/s.)*

**[R] `J09-4`** — `conclusions.tex`, contribución 1. Cuatro palabras:

> …con modelos desde un MLP hasta ResNet-50, VGG16 y Transformers, sobre
> ~~hardware T4 y L4~~ **una T4, con las cargas heterogéneas y la ablación sobre
> una L4**.

**[R] `J09-3` + `J09-13`** — `conclusions.tex`, contribución 3. Un solo
reemplazo cubre los dos:

> Se implementó desde cero el enfoque propuesto por \cite{unifiednn} —cuyos
> autores no publicaron código—, se lo ~~evaluó sobre sus propias cargas de
> referencia (grupos A y B, aquí E16 y E17) en hardware equivalente~~ **midió
> sobre sus propias cargas de referencia (grupos A y B, aquí E16 y E17) en una
> GPU de la misma arquitectura y VRAM, con cerca de un tercio de su cómputo**,
> se lo extendió a las cargas homogéneas que el trabajo original no considera y
> se cuantificó por ablación el aporte de cada componente **sobre seis de los
> diecisiete experimentos, con dos corridas por configuración**, identificando
> en los *streams* por *bucket* una mejora aplicable al diseño original.

#### `prev_concepts.tex` §3.10

**[R] `J03-O1`** — `:508-510`. Reemplazar sólo el sujeto del cociente:

> ~~el cociente entre el *throughput* agregado y la energía consumida~~
> **el cociente entre las muestras que el grupo procesó y la energía que
> consumió en hacerlo**: muestras por julio (samples/J).

El resto de la oración queda igual. **Cambio neto: nueve palabras.**

⚠️ **Y retiro mi propia objeción sobre la ecuación.** Había marcado que
$E=\sum_i P_i\Delta t_i$ no coincide con lo que calcula el código
($\bar{P}\cdot$ intervalo). Con muestreo uniforme son la misma cosa salvo un
factor $n/(n-1)$ despreciable, y la fórmula escrita es la forma estándar de
enunciar una integración numérica. **No amerita tocarla.**

**[+f] `J03-O2` · `J07-2` · `J04-12`** — una oración al final del párrafo de
muestreo. Cierra tres puntos, dos de ellos bloqueantes:

> En esta tesina la potencia se muestrea cada 0,5 segundos desde un hilo de
> fondo, con el mismo instrumento y el mismo período en las cuatro estrategias.
> La lectura es del dispositivo y no del sistema —no incluye el consumo del
> anfitrión— y no se descuenta el consumo en reposo.

⚠️ Falta la exactitud declarada por NVIDIA. Es una cita a buscar, no está en el
repo.

#### `method.tex` §4.2

**[R] `J04-1`** — `:62-65`. Reemplazar la mitad de una oración:

> …cada *job* compila su modelo al inicio de su entrenamiento y lo hace en
> solitario, de modo que el costo de *warm-up* ~~se paga una vez por *job*, se
> acumula linealmente y~~ no sufre contención de CPU ni de GPU con otras
> compilaciones en curso. **Como los *jobs* de un grupo comparten arquitectura,
> además, ese costo se paga una vez por grafo distinto y no una vez por *job*:
> el primero compila y los siguientes reutilizan el resultado. Cada corrida
> arranca con la caché de compilación vacía, de modo que el costo se mide
> siempre en frío.**

**[+f] `J04-2`** — una cláusula donde se describe el *baseline*:

> …simplemente itera sobre la lista de *jobs* y llama al ciclo de entrenamiento
> para cada uno**, con todos los núcleos del anfitrión disponibles para la carga
> de datos, ya que no compite con ningún otro proceso**.

Y sumar tamaño de lote y épocas **a la Tabla 5.1 que ya existe**.

#### `method.tex` §4.5 — equivalencia

**[R] `J05-1`** — `:1084-1085`. El párrafo trata sobre gestión de optimizadores,
y la Tabla A.1 **sí respalda** eso: pone «Trayectoria del optimizador» en el
bloque *Exactamente igual*. Lo que sobra es el salto de vocabulario a
«convergencia» y a «validez de los resultados», que dependen además del orden de
lotes, del *dropout* y de las muestras por época — las tres filas de los otros
dos bloques:

> ~~Esto garantiza que la convergencia de cada sub-modelo sea idéntica a la que
> tendría entrenado de forma aislada, preservando la validez de los resultados
> de entrenamiento.~~
>
> **Esto preserva la trayectoria del optimizador de cada sub-modelo: dado el
> mismo gradiente, la actualización es la del entrenamiento aislado. El
> Apéndice A precisa el alcance de esa equivalencia y qué queda fuera de ella.**

**[R] `J05-1`** — `:773-775`. Dos palabras. La afirmación sobre el gradiente es
correcta (Lema A.1); le falta la condición del lote:

> …es entonces exactamente el que tendría entrenando aislado **sobre el mismo
> lote**, y un *backward* fusionado equivale a $K$ *backwards* independientes.

⚠️ `:776-780` **ya remite al apéndice con el encuadre correcto** —«precisa su
alcance: qué se preserva de forma exacta, qué solo en distribución y qué…»—.
No hay que agregar nada ahí.

#### `method.tex` §4.5

**[+f] `N1` · `J05-3` · `J08-6`** — el pasaje de `:617-625` **ya explica** que la
captura de CUDA Graphs no tolera *streams* dinámicos. Falta sólo lo que la
distingue de las otras estrategias:

> **Esa captura es además lo que separa a la rama *compile* de lo que compilar
> significa en las demás estrategias: la secuencial, MPS y Ray compilan sus
> modelos sin capturar el paso en un grafo, porque no imponen la forma de lote
> constante que la captura exige. Al comparar configuraciones compiladas se
> contrastan entonces despliegues completos, y no un mismo tratamiento aplicado
> a cuatro estrategias.**

**[+f] `J05-19` · `J10-O4`** — donde §4.5 describe la vectorización:

> …**cada sub-modelo consume su propia secuencia de números aleatorios, de modo
> que sus máscaras de *dropout* son independientes entre sí.**

#### `experiments.tex` §5.1

**[+f] X1 · `J04-3` · `J06-1`** — al «Protocolo de medición». **Una oración
reemplaza la tabla que había propuesto**, porque el dato resultó uniforme:

> Las tres estrategias concurrentes ejecutaron los $K$ trabajos en simultáneo en
> todos los experimentos, con una excepción: bajo Ray con compilación en E06 el
> presupuesto de memoria del anfitrión limitó la concurrencia a 13 y 14 trabajos
> en dos de las tres repeticiones.

**[+f] `N4`** — a «Hardware» o al «Protocolo». Es la más importante de las seis:

> El anfitrión aporta ocho núcleos, y cada estrategia los reparte según su
> forma: la ejecución secuencial y el Modelo Unificado alimentan un único
> proceso con los ocho, mientras que MPS y Ray los dividen entre sus $K$
> procesos, que en los grupos más numerosos quedan con uno cada uno. La cantidad
> total de trabajo de carga es comparable; su organización no, y esa diferencia
> acompaña al ahorro del *loader* compartido cada vez que éste aparece.

#### `experiments.tex` §5.3

**[R] `J04-1`, segunda ubicación** — `:479-481`. **Ningún jurado la marcó**, y es
el mismo mecanismo equivocado que §4.2:

> …compilar un único grafo que cubre los $K$ sub-modelos amortiza el *warm-up*
> una sola vez, ~~mientras que MPS y Ray lo pagan en cada proceso~~
> **mientras que bajo MPS y Ray los procesos arrancan a la vez y compilan en
> paralelo, de modo que ninguno alcanza a aprovechar lo que compilaron los
> demás**.

**[R] `J06-2`** — `:473-474`. El liderazgo de MPS en E07 y E09 cae dentro del
ruido de las repeticiones:

> …sin compilar, MPS lidera los cinco experimentos —entre $1.31\times$ en E08 y
> $2.48\times$ en E09—, ~~Ray lo sigue de cerca~~ **con Ray a distancia
> indistinguible de la variabilidad entre corridas en E07 y E09, y algo por
> detrás en los otros tres**.

⚠️ **Y retiro otra objeción propia.** Busqué en §5.3 la afirmación sobre E04
compilado que el jurado citaba (1021 contra 1023 s). El texto reporta
$1.68\times$ para E04, que es el mismo valor con y sin compilar. **No hay
afirmación que corregir.**

#### `experiments.tex` §5.4

**[+f] `J07-1`** — al párrafo de potencia, `:742`:

> …caen dentro del $\pm5$ % de la potencia secuencial. **En los modelos grandes
> las cuatro convergen cerca de los 64 W sobre un límite de dispositivo de 70 W,
> y ninguna combinación del banco superó los 67: la convergencia no es un efecto
> del techo de potencia.**

**[R] `J07-15`** — `:744-746`. La correlación pasa de evidencia a verificación:

> …el ahorro de energía es casi enteramente el de haber terminado antes,
> ~~lo que explica que el logaritmo de la energía relativa y el del tiempo
> relativo correlacionen a $r=0.89$~~ **algo que la correlación de $r=0.89$
> entre el logaritmo de la energía relativa y el del tiempo relativo acompaña
> sin demostrar: la energía se obtiene como producto de la potencia media por el
> tiempo, de modo que esa correlación verifica consistencia antes que aportar
> evidencia**.

**[R] `J07-9`** — `:706-708`. La conclusión de HPO separa las dos preguntas:

> ~~La conclusión práctica es que la poda es una excelente política de tiempo y
> una mala política de energía por unidad de trabajo: quien optimice consumo y
> no latencia debería preferir MPS incluso en HPO.~~
>
> **La conclusión práctica distingue dos preguntas. Por muestra procesada la
> poda es una mala política, y quien mire esa métrica preferirá MPS incluso en
> HPO; pero la búsqueda que la poda completa cuesta menos energía en términos
> absolutos, precisamente porque hace menos trabajo. Cuál de las dos importa
> depende de si se compara el costo de un mismo trabajo o el de llegar a un
> resultado, y esto último debe leerse junto a la calidad que cada política
> encuentra (\S\ref{sec:exp:quality}).**

#### `experiments.tex` §5.7

**[R] `J07-3`** — el marco de la sección. Dos cambios chicos, uno de ellos en el
título:

> ~~Invariancia de la calidad del entrenamiento~~
> **Sensibilidad de la calidad del entrenamiento a la concurrencia**

Y donde se enuncia el resultado, cambiar la afirmación de existencia por una de
detección:

> …**no se detecta degradación por encima de la variabilidad entre corridas del
> propio *baseline*, y las desviaciones que sí la superan son de a lo sumo 1,4
> puntos**.

⚠️ Los conteos —«34 de 39», «30 de 39»— **cambian con F5** y hay que reescribirlos
después de regenerar, no antes.

**[+f] `J07-4`** — una cláusula donde §5.7 enuncia su alcance. El reparo ya está
escrito en `appendix.tex:326-341`; falta el puntero:

> …**Lo que se verifica es la calidad de cada sub-modelo por separado. En los
> ensambles, la calidad del comité agregado depende además de cuánto difieran
> sus miembros, y el *loader* compartido del Modelo Unificado reduce una de las
> fuentes de esa diversidad: el Apéndice A acota el efecto y su signo, que no es
> ambiguo, pero ninguna medición de este capítulo es sensible a él.**

#### `experiments.tex` §5.10 — la síntesis

**[R] `J08-1`** — `:1758-1770`. El párrafo deja de tener números propios y cita
los de la Tabla integral, que es la que la sección viene leyendo:

> …Sobre ~~los once experimentos del banco su pico mediano es $1.14\times$ el
> del *baseline* y en ninguno pasa de $1.47\times$, contra medianas de
> $2.07\times$ en MPS y $2.20\times$ en Ray que llegan hasta $4.7\times$ en los
> dos casos~~ **los quince, la Tabla~\ref{tab:integral} da un pico mediano de
> [·] para el Modelo Unificado contra [·] de MPS y [·] de Ray, y su rango se
> mantiene por debajo del de las otras dos en todo el banco**: la
> Figura~\ref{fig:energy_vs_vram} muestra…

**[·]** = leer del render nuevo. **No escribir estos números antes de F1.**

**[R] `J08-1`** — el mismo párrafo, `:1765-1767`. La figura no muestra clases de
tamaño, así que la afirmación tiene que apoyarse en lo que sí muestra:

> …la Figura~\ref{fig:energy_vs_vram} muestra que esa concentración sobre el
> $1\times$ de memoria ~~es sistemática en las tres clases de tamaño y no un
> promedio afortunado~~ **no es un promedio afortunado: los puntos del Modelo
> Unificado se apilan contra el eje mientras MPS y Ray se despliegan hacia la
> derecha**, mientras…

Si en cambio **F6** genera la figura facetada, la frase original queda válida y
este reemplazo no hace falta. **Decidir después de F6, no antes.**

#### `tesina.bib` y `related.tex` §2.1

**[R] `J02-3`** — tres entradas. Reemplazos directos, verificados:

```bibtex
@inproceedings{zico,
    author    = {Lim, Gangmuk and Ahn, Jeongseob and Xiao, Wencong and
                 Kwon, Youngjin and Jeon, Myeongjae},
    title     = {Zico: Efficient {GPU} Memory Sharing for Concurrent
                 {DNN} Training},
    booktitle = {2021 USENIX Annual Technical Conference (USENIX ATC)},
    year      = {2021}
}
```

En `salus`, sólo el título: *Fine-Grained {GPU} Sharing Primitives for Deep
Learning Applications*. En `nnensembles`, `@article` con
`journal = {IEEE Transactions on Pattern Analysis and Machine Intelligence}`.

**[R] `J02-2`** — `related.tex:93-95`. Separar las dos métricas, que el texto
funde:

> En *workloads* mixtos, Salus reporta ~~mejoras de entre $2\times$ y $7\times$
> en tiempo de completitud de *jobs* y una utilización de GPU sostenida por
> encima del 80\,\% frente al 30\,\% de la ejecución exclusiva~~ **una mejora de
> $3.19\times$ en el tiempo medio de completitud de los *jobs* de entrenamiento
> y de $2.38\times$ en utilización de GPU durante el ajuste de
> hiperparámetros**.

⚠️ **Se cae el «80 % frente al 30 %»** salvo que se lo encuentre en el paper con
figura y sección. Si aparece, se lo repone con esa referencia.

#### `conclusions.tex` — cierre

**[R] `J09-1`** — `:137-139`. Corrige el criterio y ata los números a su celda:

> con las estrategias adecuadas —~~en particular CUDA MPS para modelos medianos
> y grandes, y el Modelo Unificado para cargas homogéneas de modelos
> pequeños~~ **MPS cuando los trabajos no comparten datos, y el Modelo Unificado
> cuando el producto entre el tamaño del modelo y la cantidad de trabajos deja
> margen para repartir**— es posible obtener reducciones de tiempo de hasta
> $5.8\times$ y de energía de hasta $6\times$ sobre una única GPU de gama media
> **—las dos en el mismo experimento, el más favorable del banco—**, haciendo
> más accesible…

⚠️ **No agregar una mediana acá.** Sería el estadístico central que falta, pero
sale de las tablas resumen que **F1** regenera: si se escribe ahora, hay que
reescribirlo después.

#### `appendix.tex` — Tabla A.1 y Proposición A.4

**[+f] `J10-O1`** — una cláusula dentro de la celda que ya existe, sin agregar
proposición nueva:

> Trayectoria del optimizador · Proposición A.4, para las tres familias
> utilizadas. **Con precisión mixta el escalador de pérdida es único por
> *bucket*, de modo que un desborde en cualquier sub-modelo saltea el paso de
> todos: la igualdad vale entre desbordes.**

**[R] `J10-O2`** — punto (3) del enunciado. Se invierte la conclusión:

> ~~(3) Bajo AdamW, el decaimiento desacoplado no depende del gradiente, con lo
> que no se reescala y la invariancia se pierde aun con $\varepsilon=0$.~~
>
> **(3) Bajo AdamW la conclusión de (2) se mantiene: el decaimiento desacoplado
> no depende del gradiente, de modo que es idéntico en ambas formulaciones y
> promediar perturba la trayectoria sólo por la vía de $\varepsilon$. La
> invariancia sí se pierde si el escalado $1/K$ se compensa elevando la tasa a
> $K\eta$, porque entonces el decaimiento se multiplica por $K$.**

**[R] `J10-O2`** — el paso (3) de la demostración:

> ~~(3) El decaimiento desacoplado actúa como $\theta \leftarrow
> \theta(1-\eta\lambda)$, expresión en la que el gradiente no interviene;
> ninguna reparametrización de $\varepsilon$ lo compensa.~~
>
> **(3) El decaimiento desacoplado actúa como $\theta \leftarrow
> \theta(1-\eta\lambda)$, expresión en la que el gradiente no interviene: es la
> misma con $\bar{\mathcal{L}}$ y con $\mathcal{L}$, de modo que la única
> perturbación que queda es la de (2). Compensar el escalado elevando la tasa a
> $K\eta$ sí la rompe: el decaimiento pasa a $\theta(1-K\eta\lambda)$.**

**[R] `J10-O2`** — la oración de cierre de la sección:

> …mientras que el promedio la rompe en SGD, la perturba en Adam
> ~~y la rompe en AdamW~~ **y en AdamW por la vía de $\varepsilon$**. Sumar no es
> una convención de escritura.

#### `appendix.tex` A.8

**[+f] `J05-19` · `J10-O4`** — `:352-353`, una cláusula donde ya se afirma:

> Cada máscara sigue siendo Bernoulli($p$) e independiente **—la vectorización
> se configura para que cada sub-modelo consuma su propia secuencia de azar—**,
> por lo que tampoco aquí se altera la distribución marginal.

#### Balance

**6 reemplazos, 6 cláusulas u oraciones.** Cero párrafos nuevos, cero tablas
nuevas, ningún nombre de función ni de bandera. **El neto sobre las 110 páginas
son unas quince líneas.**

Dos objeciones propias retiradas al redactar —la ecuación de §3.10 y la
afirmación sobre E04— y **una ubicación nueva encontrada**: `experiments.tex:480`
repite el mecanismo equivocado de `J04-1` y ningún jurado la vio.

---

### Las fases, en orden

**Decisión del autor (2026-09-09).** Nada de `.tex` hasta el final:

1. **Análisis** — punto por punto, contra la fuente primaria. Se acumula todo en
   `[>]`, `[~]` y `F<n>`. **Sin tocar el documento.**
2. **Arreglos de código** (Tanda 0) — todos juntos, una regeneración, copia del
   render entero.
3. **Bajada de texto** — agrupada por archivo, ya con los números nuevos.
4. **Lectura final del autor** — sobre el documento ya corregido. Va a marcar
   puntos nuevos, y esos entran como una segunda vuelta.

Estamos en la fase 1.

### La bajada va agrupada por archivo

No punto por punto: **un pase por `.tex`**. Cuando todos los puntos que tocan
`method.tex` estén en `[>]`, se abre el archivo una vez y se bajan juntos. Diff
revisable, y no se toca el mismo archivo quince veces con quince commits.

Compilación **al final y de una sola pasada**, con `main.pdf` copiado a
`main-anotado.pdf` antes — `tectonic` pisa las anotaciones.

---

## Resoluciones

Lo que se decidió, con la verificación que lo sostiene y la bajada pendiente.
Cada una cierra varios puntos del checklist a la vez.

### R1 — El `mode` de `torch.compile` difiere por estrategia, y hay razón

**Estado**: decidido, falta bajada.
**Cierra**: `J05-3`, `J08-6`, `N1`. Reclasifica `J04-1`.

#### Lo verificado en el código

| Estrategia | Llamada | `mode` | CUDA Graphs |
| --- | --- | --- | --- |
| Secuencial | `train_one` → `maybe_compile` | `default` | no |
| MPS | `train_one` → `maybe_compile` | `default` | no |
| Ray | `maybe_compile` ×2 | `default` | no |
| **Modelo Unificado** | `torch.compile(..., mode="reduce-overhead")` | **`reduce-overhead`** | **sí** |

Fuentes: `fugue/src/fugue/helpers/training.py:281-292` (el docstring lo dice
explícitamente: *"Default `default` preserves seq/MPS/Ray behavior; the unified
model passes `reduce-overhead` to enable CUDA Graphs"*),
`fugue/src/fugue/core/executors/unified.py:1031`.

#### El mecanismo, en orden causal

1. **La fusión exige shapes estáticas.** La pérdida vectorizada sobre $K$
   sub-modelos apilados no tolera un último lote de tamaño distinto, así que el
   Unificado corre con `drop_last_train=True` (`unified.py:598`, `:909`, `:949`).
   Es opt-in: el default de `create_loaders` es `False`
   (`training.py:246`) y ningún otro ejecutor lo pide.
2. **Shapes estáticas habilitan CUDA Graphs.** `reduce-overhead` no es un
   privilegio que se le concedió al Unificado: es un subproducto de una
   restricción que ya tuvo que aceptar — y que **ya paga**, en las muestras del
   lote descartado que el Apéndice A cuantifica (Prop. A.9).
3. **Y CUDA Graphs cuesta los streams.** Al capturar el grafo, los side-streams
   por sub-modelo se caen: son incompatibles con la captura
   (`unified.py:1139-1145`). En el CSV se ve: **toda corrida compilada del
   Unificado tiene `s:0`**. No hay una sola con `s:1`.

#### Por qué no corresponde dárselo a las otras tres

Dos razones, y **ninguna es "no se puede"** — con `drop_last=False`
`reduce-overhead` no falla, cudagraphs captura dos grafos, uno por shape. Decir
que era imposible es más fuerte de lo que el código sostiene.

1. **Ponerles `drop_last=True` sería degradarlas**: verían menos muestras que
   hoy, sólo para lograr simetría de tratamiento. Se cambia validez por
   uniformidad.
2. **Bajo MPS, cudagraph trees mantiene un pool de memoria privado por grafo.**
   Con $K$ procesos son $K$ pools en una T4 de 16 GB, justo donde MPS ya es la
   peor de las cuatro (mediana 1,92–1,96). ⚠️ **Hipótesis no medida** — sirve
   como argumento de razonabilidad, no como dato.

#### Qué contamina y qué no

Verificado contra `master_groups.csv`, E06 ($K=15$, MLP, la celda más
*launch-bound* del banco), medias de 3 corridas:

| | sin compilar | compilado |
| --- | --- | --- |
| seq | 78,7 s | 102,3 s |
| MPS | 44,9 s | 82,9 s |
| Ray | 43,6 s | 62,6 s |
| **Unificado** (`vf:1,s:1,fl:1`) | **13,3 s** | **18,4 s** (`s:0`) |

- **El 5,8× NO está contaminado.** $78{,}7 / 13{,}3 = 5{,}92$: es
  secuencial-sin-compilar contra unificado-sin-compilar. El titular de la tesina
  no toca la asimetría del `mode`.
- **Compilar empeora a las cuatro** en E06. Corridas de 13–100 s: el warm-up no
  amortiza.
- **Donde sí puede inflar es en los puntos de equilibrio.** El Unificado
  amortiza ~4× antes (268 s contra 1008/1322/1325 s, §5.8), que es justo lo que
  se esperaría si una estrategia recibe Inductor + CUDA Graphs y las otras tres
  Inductor a secas. El argumento del punto anterior **explica por qué no se
  puede separar; no hace que la mezcla no esté.**

#### La bajada

Un párrafo en **§4.5** (o §5.1) que diga los tres pasos de la cadena causal en
orden: fusión → shapes estáticas → `reduce-overhead` → CUDA Graphs → caída de
los streams. Con eso quedan contestadas tres objeciones de una, y con un
mecanismo en vez de una disculpa.

Y en **§5.8**, una oración: la comparación es entre **despliegues completos**
—cada estrategia compilada como sus propias restricciones lo permiten— y no
entre tratamientos idénticos. Más el reencuadre de `+compile`/`−streams` como
inseparable por construcción, no como celda faltante.

#### La pregunta de defensa que queda viva

*"Si seq/MPS/Ray adoptaran `drop_last=True`, ¿también podrían usar
`reduce-overhead`?"* Para las cargas homogéneas la respuesta es probablemente
sí. Se contesta con el argumento de arriba (degradarlas por simetría es mal
negocio), o se cierra con una corrida barata. **No la dejes sin respuesta
preparada.**

---

### R2 — La instrumentación, leída del código

**Estado**: verificado, falta bajada.
**Cierra**: `J03-O2`, `J07-2`, `J04-12`, `J05-19`, `J10-O4`, `J07-15`.
**Avanza parcialmente**: `J03-O15`, `J07-12`.

Nada de esto estaba mal en la tesina: **estaba sin declarar**. El código tiene
las respuestas, sólo hay que escribirlas.

#### Energía y utilización — `helpers/hardware.py:565-676`

| Qué | Valor | Fuente |
| --- | --- | --- |
| Mecanismo | hilo de fondo *daemon*, `pynvml` | `:588-596` |
| Intervalo | **0,5 s**, idéntico en las cuatro estrategias | `seq.py:52`, `mps.py:218`, `ray.py:504`, `unified.py:1811` |
| Potencia | `nvmlDeviceGetPowerUsage` (mW → W) | `:620` |
| Utilización | `nvmlDeviceGetUtilizationRates(...).gpu` | `:619` |
| VRAM | `nvmlDeviceGetMemoryInfo(...).used`, se toma el máximo | `:621-622`, `:663` |
| Límite del sistema | **dispositivo**, no host | `:620` |
| ¿Se resta el ocioso? | **no** | `:665-671` |
| Integración | $E = \bar{P} \cdot (t_{\text{últ}} - t_{\text{prim}})$ | `:669-671` |

El default de `GPUMonitor` es 0,2 s, pero **los cuatro ejecutores lo pisan con
0,5 s**. Mismo hilo, mismo período, misma función: la comparación entre
estrategias es homogénea en instrumentación. Eso es exactamente lo que `J04-12`
pedía confirmar, y la respuesta es favorable.

#### Lo que esto confirma, y agrava, sobre `J07-15`

El jurado sospechaba que el $r=0{,}89$ entre log-energía y log-tiempo era «casi
una identidad algebraica», y pedía distinguir si $\bar{P}$ es una medición
independiente o el cociente $E/T$.

**Es peor que «casi».** La dirección es al revés de lo que el jurado
contemplaba: $\bar{P}$ *sí* es la media independiente de las lecturas de NVML,
y **$E$ se deriva de ella** como $\bar{P} \cdot T$ (`:669-671`). Entonces
$\log E = \log \bar{P} + \log T$ **exactamente**, por construcción. El $r=0{,}89$
no mide asociación entre dos cantidades observadas: mide que $\log\bar{P}$ varía
poco frente a $\log T$.

La corrección que el jurado propone —presentarlo como verificación de
consistencia y no como evidencia— **es la correcta**, y el motivo es más fuerte
del que él tenía. Vale la pena subirlo de menor a mayor.

#### Aleatoriedad bajo `vmap` — cierra `J05-19` y `J10-O4`

`randomness="different"` (`unified.py:476` y `:502`). Es justo el supuesto del
que depende la independencia de máscaras de *dropout* que afirma la Obs. A.8 sin
justificarla. Una oración en §4.5 y otra en A.8, y quedan las dos.

#### Lo que sigue faltando

- **La exactitud declarada por NVIDIA** para `nvmlDeviceGetPowerUsage`. No está
  en el código: es una cita de documentación, no una pregunta al repo.
- **Que dos lecturas consecutivas no se repitan** (`J07-2`). A 0,5 s está
  cómodamente por encima del refresco del contador, pero **no lo verifiqué**:
  el CSV guarda resúmenes, no la serie de muestras.
- **El número de muestras por corrida** no se almacena. Es $\approx T_{group}/0{,}5$,
  y decirlo así es honesto.
- **`J07-12`**: ya sabemos qué contador es y a qué intervalo. Lo que falta es el
  contraste contra `torch.cuda.max_memory_reserved()` que el jurado pedía, y eso
  necesita corrida. Además se confirman **los dos sesgos que él anticipó**:
  muestreado (puede perder un pico transitorio) y *device-wide* (incluye el
  contexto CUDA y lo que haya de otros procesos).
- **`J03-O15`**: el valor está confirmado —$\lfloor 100/k \rfloor$,
  `mps.py:146`— pero la medición de semántica que pedía el jurado (dos clientes
  al 50 %, uno ocioso, ¿el otro supera su mitad?) sigue necesitando GPU.

---

## Clasificación: qué puedo resolver solo y qué no

Cada punto está clasificado en dos categorías. **El default es `AUTO`**: si un
punto no lleva etiqueta, es `AUTO`. Los 14 que necesitan algo tuyo llevan
`⚠️ VOS` bien visible, y están listados juntos más abajo.

**`AUTO` (158 de 172)** — puedo resolverlo de punta a punta: la corrección sale
del propio documento, del `.bib`, del código de `fugue` o de los CSV de las 504
corridas. No necesito preguntarte nada para producir el cambio.

**`⚠️ VOS` (14 de 172)** — no puedo avanzar sin un insumo tuyo, por una de tres
razones:

- **`corrida`** — hace falta ejecutar algo en GPU. La campaña está cerrada, así
  que reabrirla es decisión tuya (cuesta plata y tiempo).
- **`alcance`** — es una decisión editorial o de alcance, tuya y de tu director.
  No es algo que yo deba decidir por vos.
- **`personal`** — es texto tuyo y no lo voy a escribir yo.

**Una aclaración que importa.** `AUTO` significa *"no necesito un insumo tuyo
para producirlo"*, **no** *"se mergea sin que lo leas"*. Es tu tesina: cada
cambio de redacción lo vas a querer leer. La distinción útil acá es si puedo
avanzar o me quedo trabado, no si podés saltear la revisión.

### Por qué tantos caen en `AUTO`

Porque el insumo que los jurados pedían existe, solo que no está en el PDF:

- `fugue/runs/master_groups.csv` (504 filas) trae `max_parallel`,
  `num_workers`, `scheduler`, `timestamp`, `cpu_cores`, `gpu_name`. Eso es
  exactamente el $k^*$ de **X1**, el orden de corridas de `J06-8` y el
  planificador de `J06-4`.
- `master_individual.csv` (3078 filas) trae `seed`, `batch_size`, `lr`, `amp`,
  `final_val_acc`. Eso habilita el protocolo de semillas (`J07-19`), el TOST y
  la mínima diferencia detectable (`J07-3`), y la dispersión de las tres
  repeticiones (`J06-2`).
- El código de `fugue` responde casi todo lo que se pedía "declarar": el `mode`
  de `torch.compile`, la política de caché, el intervalo de muestreo de NVML, el
  `randomness` de `vmap`, el tope de MPS.

### Tres cosas que el código ya contestó, y que cambian objeciones

Las verifiqué al clasificar. Cambian el veredicto de varios puntos:

1. **`mode="reduce-overhead"` sí se usa** (`fugue/src/fugue/core/executors/unified.py:16`).
   La captura de CUDA Graphs ocurre. `J05-3`, `J03-O11` y la mitad de **X2** se
   reducen a "hay que documentarlo", no a "la afirmación no se sostiene".
2. **La caché de Inductor se borra antes de cada corrida compilada**
   (`fugue/src/fugue/core/cli.py:279`, comentario explícito: *"wipes this dir
   before each compiled run so torch.compile warmup from scratch, so repeated
   runs are comparable"*). **El mecanismo que postula `J04-1` es probablemente
   falso**, y con él se cae o se reduce mucho ese bloqueante. Hay que
   confirmarlo leyendo el flujo completo antes de darlo por muerto.
3. **`randomness="different"`** (`unified.py:476`),
   **`CUDA_MPS_ACTIVE_THREAD_PERCENTAGE = 100 // eff_parallel`**
   (`mps.py:146`), y **`GPUMonitor(interval_s=0.5)`** idéntico en los cuatro
   ejecutores. Cierran `J05-19`, `J10-O4`, `J03-O15` y buena parte de `J03-O2`,
   `J07-2` y `J04-12`.

### Los 14 que te necesitan

| ID | Por qué | Qué necesito de vos |
| --- | --- | --- |
| `J01-1` | alcance | Reescribir el objetivo, o correr E16/E17 con baseline. Es la contribución 3: la decisión es tuya y de tu director. |
| `J01-9` | alcance | Declarar 2-3 preguntas de investigación al frente cambia el encuadre de la tesina. No lo decido yo. |
| `J01-17` | alcance | El título dice "paralelismo" y el trabajo hace concurrencia. Cambiarlo a esta altura es tu llamada. |
| `J02-1` | alcance | HFTA como baseline. Medirlo, o justificar por escrito por qué no. Es la objeción más cara del banco. |
| `J04-2` | corrida | Control "secuencial con $w$ máximo" en E01, E02 y E06, para saber si el baseline está limitado por el DataLoader. |
| `J04-4` | corrida | MPS **sin** `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` en E01, E06 y E12. Seis corridas. |
| `J04-5` | corrida | Celda "Ray sobre MPS" en un ensamble y un HPO, para aislar el orquestador. |
| `J04-6` | corrida | RSS del coordinador de Ray y de los hijos de MPS con `psutil`. Minutos de corrida. |
| `J05-2` | corrida | Verificar que `running_mean`/`running_var` de un sub-modelo congelado quedan bit a bit iguales al aislado. Ningún número publicado depende de esto. |
| `J07-4` | corrida | *Accuracy* del comité agregado en los seis ensambles. Si las predicciones no quedaron guardadas, son seis re-evaluaciones sin reentrenar. |
| `J08-2` | corrida | Instrumentar el tiempo de la primera iteración para medir $C$ por estrategia. Es el número central de §5.8. |
| `J08-12` | corrida | Fracción del paso que E16 pasa esperando datos. Un contador alrededor del `next()` del loader. |
| `J08-13` | corrida | *Baseline* + *Compile* y *Baseline* + *Streams* en E06 y E15, para identificar la interacción vmap × compile. |
| `J09-3` | alcance | Misma decisión que `J01-1`, del lado de las conclusiones. Van juntas. |

**Y uno que no es objeción de jurado pero es tuyo**: `T1.2`, los
agradecimientos. `src/acknowledgment.tex` está vacío. Los escribís vos o saco el
`\chapter*` de `main.tex` hasta que estén — decime cuál.

### Cómo se reparten

| | Bloq. | May. | Men. | Total |
| --- | --- | --- | --- | --- |
| `AUTO` | 16 | 77 | 65 | **158** |
| `⚠️ VOS` | 5 | 7 | 2 | **14** |

De los 21 bloqueantes, **16 los puedo resolver solo**. Los 5 que no son
`J01-1`, `J02-1`, `J04-2`, `J05-2` y `J07-4`: dos tocan alcance y tres
requieren GPU.

---

## Estado

| Jurado | Tramo | Págs. | Bloq. | May. | Men. |
| --- | --- | --- | --- | --- | --- |
| J01 | Resumen + Cap. 1 Introducción | 1–13 | 2 | 8 | 8 |
| J02 | Cap. 2 Trabajos Relacionados | 14–19 | 3 | 8 | 7 |
| J03 | Cap. 3 Preliminares | 20–30 | 2 | 15 | 6 |
| J04 | Cap. 4 §4.1–4.4 framework y estrategias | 31–37 | 3 | 4 | 7 |
| J05 | Cap. 4 §4.5–4.7 Modelo Unificado | 37–49 | 2 | 10 | 7 |
| J06 | Cap. 5 §5.1–5.3 diseño y tiempo | 50–63 | 2 | 8 | 5 |
| J07 | Cap. 5 §5.4–5.7 energía, VRAM, calidad | 64–83 | 4 | 9 | 7 |
| J08 | Cap. 5 §5.8–5.11 compile, ablación, síntesis | 80–94 | 1 | 11 | 6 |
| J09 | Cap. 6 Conclusiones | 95–100 | 1 | 6 | 8 |
| J10 | Apéndice A + Bibliografía | 101–110 | 1 | 5 | 6 |

---

## Lo que NO está roto

Conviene tenerlo a la vista mientras se trabaja la lista, porque la lista da una
impresión peor que la real.

- **Los números por experimento reproducen sin excepción.** J06 verificó contra
  las tablas las tres parejas de ensamble, el liderazgo del Modelo Unificado en
  los cinco compilados de CV y todos los rangos de HPO. Los problemas están en
  **los agregados y en el diseño**, no en las mediciones.
- **El tratamiento de `utilization.gpu` es correcto**: métrica temporal, no
  ocupación de SMs, y esa distinción es el argumento de §5.6. Era la trampa más
  probable del tema y no cayó.
- **La honestidad metodológica está por encima del promedio**: declara el tope
  de SMs de MPS, los modos de cómputo distintos, el confundido
  `+compile`/`−streams`, el $n=2$ de la ablación, y reporta un resultado
  negativo (pérdida fusionada) con su mecanismo.
- **El Apéndice A está bien concebido**: separa igualdad exacta, igualdad en
  distribución y desigualdad acotada. Tiene un hueco, no un derrumbe.

El patrón de casi todas las objeciones graves es el mismo y es tratable: **el
documento declara un límite en un capítulo y lo abandona en el siguiente.** La
mayoría se arregla propagando condiciones que el propio texto ya escribió.

---

## Ruta de trabajo

Cuatro tandas por costo, no por capítulo. Cada una agrupa puntos del checklist
de abajo.

### Tanda 0 — Arreglos de código en `fugue`

Van todos juntos, con una sola regeneración. Ver
[Arreglos de código en `fugue`](#arreglos-de-código-en-fugue).

- [ ] **F1** `_one_scheduler` / `_best_scheduler` seleccionan por tiempo y se
      reporta otra métrica. Cierra `J07-10` y `J06-4`. **No necesita GPU.**
- [ ] **F3** Agregar **dispersión** a las tablas base (`table_base_cv`,
      `table_base_ensemble`, `table_hpo`): desvío o rango de las 3
      repeticiones en la columna de tiempo. Y **definir las barras de error** en
      los epígrafes de las Figuras 5.3–5.5, 5.7–5.9, 5.11–5.13 y 5.16–5.19, que
      hoy no dicen qué son. Cierra `J06-2` y `J07-16`. **No necesita GPU** — el
      dato ya está en las 3 corridas de cada celda.
- [ ] **F4** Emitir **potencia media absoluta en W** —y el límite de potencia
      del dispositivo— junto a las relativas. El dato sale de
      `energy_group / T_group`, que ya está en el CSV. Cierra `J07-1`, y
      **convierte la objeción en defensa**: muestra que la placa está al 90 %
      del TDP y no clampeada. **No necesita GPU.**
- [ ] **F5** Corregir la banda de `gen_quality.py:191`: usar
      $2\sqrt{\sigma_b^2+\sigma_x^2}$ —el desvío de la **diferencia**— en vez de
      $2\sigma$ del *baseline* solo; y **manejar el caso $\sigma_b = 0$** (E05 y
      E06 dan banda $\pm0{,}00$, con lo que cualquier desviación dispara).
      **Reduce las detecciones de 10 a 5** en la rama compilada: es a favor.
      Emitir además la mínima diferencia detectable. Cierra parte de `J07-3`.
      Ver **R7**. **No necesita GPU.**
- [ ] **F6** **Dos** figuras emiten **un panel único** donde su epígrafe y su
      texto describen **tres, por clase de tamaño**:
      `plot_energy_vs_vram` (Fig. `energy_vs_vram`, §5.10 → `J08-1`) y
      `plot_scatter_util_vs_time` (Fig. `scatter_util`, §5.6 → `J07-7`).
      **Las dos dicen «(n=15)» mientras su párrafo cita once**, y el texto de
      §5.6 llega a describir el recorrido «panel a panel».
      O se generan facetadas, o hay que reescribir los dos epígrafes y los dos
      párrafos. Tocan las mismas funciones que **F1**
      (`plotter.py:2400-2419` y `:2481-2504`), así que van juntos. Ver **R9**.
      **No necesita GPU.**
- [ ] **F7** *(en `fugue` **y** en `chorus`)* Escalar por `epoch_mask` la
      actualización de los estadísticos de normalización, para que un
      sub-modelo congelado deje de escribirlos. Hoy es incondicional en los dos
      repos: `fugue/…/unified.py:154-161` y `chorus/src/chorus/norms.py:113-116`
      son la misma línea. En ambos la máscara llega a `loss()` pero **no al
      `forward()`**, así que hay que hacerla llegar a la sustitución de las
      capas de norma — refactorización moderada, no un parche. Ver **R11**.
      **No necesita GPU** para el cambio; se valida por PR.
      ⚠️ **Fuera de la cascada**: ningún número publicado depende de esto, así
      que **no exige regenerar figuras ni tablas** y puede hacerse
      independiente de F1–F6.
      ⚠️ **Dos commits en dos repos**, en inglés los dos.
- [ ] **F2** Persistir `_measured_head_mb` al CSV. Hoy se mide en vivo
      (`ray.py:496`) y se descarta sin guardarse. Ver **R4**.
      → **Decidido (2026-09-10): se hace igual.** Sin corridas **la columna
      queda vacía para esta campaña**, así que **no afecta al documento** — pero
      es información que el banco mide y tira, y vale para quien lo use después.
      Misma categoría que **F7**: corrección hacia adelante. **No necesita GPU.**

Cuando esta tanda se cierre y se copie el render, se desbloquean los puntos
marcados ⛓️.

### Tanda 5 — El sondeo del tope de MPS (al final de todo)

- [x] ⚡ **S1** → **R29**. ✅ **CORRIDO Y CERRADO (2026-09-10)**. Los tres dentro de la banda: E01 +1,8 %, **E06 +0,2 %**, E12 −1,6 %. **El tope no explica nada ni con el 6 % de los SMs.** La salvedad pasa de «cota inferior desconocida» a «un sondeo no detectó diferencia». Cierra también `J03-O15`, `J06-10` y `J09-7`. **Corrobora `N4` de paso**

### Tanda 1 — Barato y de alto impacto (horas, sin volver a los datos)

- [~] **T1.1** Incluir `src/publications.tex` en `main.tex` — se cae el único
      puntero al repositorio y a las 504 corridas. `J01-2`, `J09-14`
      → **Decisión (2026-09-09): queda huérfano por ahora.** Se asume que va a
      terminar fuera del documento. Riesgo aceptado a conciencia: el PDF sigue
      sin decir dónde está el artefacto.
- [~] **T1.2** Llenar o quitar `src/acknowledgment.tex` (0 líneas → p. 4 en
      blanco). `J01-2`
      → **Decisión (2026-09-09): lo escribe el autor, al final de todo.** No se
      toca `main.tex`; la página en blanco se resuelve cuando llegue el texto.
- [ ] **T1.3** Corregir las entradas del `.bib`: `zico` (autores, título y venue
      equivocados; es Lim/Ahn/Xiao/Kwon/Jeon, USENIX ATC'21), `salus` (título
      inventado), `nnensembles` (mal tipada), `gilman2021concurrency` (sin
      venue). `J02-3`, `J09-12`, `J10-O12`
- [ ] **T1.4** Los errores de hecho verificables con calculadora: E08/E10 y su
      dataset, medias vs medianas en §5.6, el techo de E10/E13, "17
      experimentos" vs 15, las cifras de Salus. `J06-6`, `J07-5`, `J01-10`,
      `J02-2`
- [ ] **T1.5** Figuras que no coinciden con su epígrafe: 5.18 y 5.27 imprimen un
      panel donde el texto describe tres. `J07-7`, `J08-1`

### Tanda 2 — Publicar lo que ya está medido (días; el dato existe, falta imprimirlo)

- [ ] **T2.1** Tabla con $k^*$, $w^*$ y tope de SMs por experimento y
      estrategia. Desactiva el bloqueante que más jurados marcaron.
      `J04-3`, `J05-4`, `J06-1`, `J07-11`
- [ ] **T2.2** Dispersión en todas las tablas y definición de las barras de
      error de las figuras. `J06-2`, `J07-16`
- [ ] **T2.3** Declarar `mode` y `backend` de `torch.compile`, y la caché de
      Inductor entre repeticiones. `J04-1`, `J05-3`, `J08-2`
- [ ] **T2.4** Declarar la instrumentación de energía: frecuencia de muestreo,
      función NVML, potencias absolutas, TDP, throttle reasons.
      `J03-O2`, `J07-2`
- [ ] **T2.5** Caracterizar el baseline secuencial: *workers*, *batch*, y si
      está limitado por la entrada. `J04-2`
- [ ] **T2.6** Declarar el protocolo de semillas de las tres repeticiones.
      `J07-19`

### Tanda 3 — Alinear afirmaciones con la evidencia (días, solo escritura)

- [ ] **T3.1** Propagar al Resumen, a las contribuciones y al Cap. 6 las
      condiciones que el Cap. 5 ya escribió. `J01-3`, `J01-4`, `J01-5`,
      `J01-6`, `J09-5`, `J09-7`
- [ ] **T3.2** Bajar "invariancia de la calidad" a "ausencia de detección", y
      decir que las 12 celdas detectadas apuntan todas al mismo lado. `J07-3`
- [ ] **T3.3** Arreglar el mensaje de cierre, que contradice a §5.11. `J09-1`
- [ ] **T3.4** Corregir la Prop. A.3(3) y el alcance declarado de A.1 y A.7.
      `J10-O2`, `J10-O3`
- [ ] **T3.5** Bajar el tono de la equivalencia en `method.tex:1084` a lo que el
      Apéndice A prueba. `J05-1`
- [ ] **T3.6** Corregir las afirmaciones técnicas del Cap. 3 sobre las que se
      apoya el Cap. 5: `vmap`, CUDA Graphs, Dynamo, HyperBand, overhead de
      lanzamiento. `J03-O8` … `J03-O12`

### Tanda 4 — Requiere volver a los datos o a la campaña (la decisión difícil)

- [ ] **T4.1** Recalcular los agregados de §5.3 con denominador único, y decir
      si la fila Ray de la Tabla 5.2 es un planificador fijo o el máximo sobre
      cuatro. `J06-3`, `J06-4`
- [ ] **T4.2** Rehacer o retirar la ley $K^{0.54}$ y las otras dos, con $R^2$,
      IC y $n$. `J06-5`, `J07-8`, `J08-5`
- [ ] **T4.3** Medir el costo de compilación en frío. El dato está a mano (E07
      secuencial: 105 s → 210 s). `J08-2`
- [ ] **T4.4** Decidir qué se hace con HFTA como baseline. `J02-1`
- [ ] **T4.5** Decidir qué se hace con la reproducción de UnifiedNN que la
      contribución 3 promete y el Cap. 5 no hace. `J01-1`, `J02-8`, `J09-3`

---

## Temas transversales

Los encontraron jurados independientes sin verse entre sí. Son los que un jurado
real encuentra con seguridad, y por eso van arriba de todo.

- [>] **X1** ~~*(bloqueante)*~~ → **mayor**. Ver **R4**. $k^*$ no se reporta en
      ninguna parte. Lo marcaron 4 de 10 jurados, pero **la sospecha de fondo no
      se confirma**: `max_parallel == K` en 412 de 414 filas, así que las
      estrategias sí corrieron al mismo grado de concurrencia y el eje de la
      Fig. 5.2 mide lo que dice. Queda como divulgación.
      **Lo que sí resultó cierto es la otra mitad del reclamo de `J06-1`**: la
      configuración del DataLoader difiere, y mucho → `N4`.
      → `J04-3`, `J05-4`, `J06-1`, `J07-11`
- [ ] **X2 — `torch.compile`: ni la caché ni el `mode` se declaran.** Lo
      marcaron 4. §4.2 postula que el warm-up "se acumula linealmente", que es
      falso con Dynamo cacheando por *code object*; y la captura de CUDA Graphs
      de §4.5 no ocurre sin `mode="reduce-overhead"`.
      → `J03-O11`, `J04-1`, `J05-3`, `J08-2`
- [ ] **X3 — La equivalencia se afirma más fuerte de lo que el Apéndice A
      prueba.** Lo marcaron 3. `method.tex:1084` dice «idéntica a la aislada»;
      el apéndice lo niega en tres de las seis filas de su propia tabla.
      → `J05-1`, `J07-3`, `J10-O1`
- [ ] **X4 — La contribución 3 promete una reproducción que el Cap. 5 no
      hace.** Lo marcaron 3. Es el único objetivo falsable del documento.
      → `J01-1`, `J02-8`, `J09-3`
- [ ] **X5 — `publications.tex` fuera del build.** Lo marcaron 2, y está
      verificado: `main.tex` no lo `\input`. Es la única URL del repo fuera del
      `.bib`. → `J01-2`, `J09-14`
- [ ] **X6 — Las tres leyes $K^{\alpha}$, declaradas "resultado central", van
      sin $R^2$, sin IC y sin $n$**, con $K$ confundido con el tamaño del
      modelo y apoyadas en puntos de alto apalancamiento (E06, E03). Lo
      marcaron 3. → `J06-5`, `J07-8`, `J08-5`
- [ ] **X7 — "L4 equivalente a RTX 4090"** ignora ≈2,7× en cómputo y ≈6× en
      TDP, en un trabajo donde la energía es métrica primaria. Lo marcaron 3.
      → `J01-1`, `J02-8`, `J09-3`

---

# Hallazgos propios

Salieron de verificar las objeciones de los jurados contra el código y los CSV.
Ningún jurado los vio: leyeron el PDF, no el repo.

- [>] **N1** *(mayor)* → **R1**. **El `mode` de `torch.compile` no es el mismo
      entre estrategias, y no está declarado en ninguna parte de las 110
      páginas.** El Modelo Unificado compila con `reduce-overhead` (CUDA
      Graphs); seq, MPS y Ray con `default`. Es más grave que `J05-3`, que sólo
      objetaba que el modo no se declarara: el problema real es que **"compilar"
      significa dos cosas distintas según la fila de la tabla**, y la diferencia
      es justo el mecanismo —captura de CUDA Graphs— al que §4.5 le atribuye la
      ventaja del Unificado. Hay razón de ingeniería y es buena (ver R1); lo que
      falta es decirla.

- [>] **N2** *(menor, oportunidad)* → **R3**. **`hyperband` tiene un costo → **R3**. `hyperband` gasta 18 % más energía que ASHA por el mismo trabajo en E15. **Es un hallazgo, no un arreglo**: entra como observación en §5.4 o queda afuera. La explicación —más *trials* cortos— **no está verificada**

- [>] **N4** *(mayor)* → **R4**. **El reparto de `num_workers` es → **familia 4**. Reparto asimétrico de `num_workers` *(cuarto término en la enumeración de `method.tex:464-468`, más el reparto de los 8 núcleos en §5.1)*

- [>] **N3** *(menor)* `abstract.tex:18` lista el *throughput* agregado entre las métricas relevadas, al mismo nivel que tiempo, energía, VRAM y utilización. Con `method.tex:1278` a la vista —«solo informa en los de búsqueda de hiperparámetros»— eso lo sobrevende: es la única de las cinco que no discrimina estrategias fuera de HPO. Ningún jurado lo marcó. Se arregla con una aclaración entre paréntesis o sacándolo del listado principal. Conviene decidirlo junto con `J03-O1`, que es el mismo hilo. → **bucket D**: «*throughput* agregado (informativo en búsqueda de hiperparámetros)»

# Checklist por jurado

## J01 — Resumen + Cap. 1 Introducción (pp. 1–13)

- [>] **J01-1** *(bloqueante)* El único objetivo específico falsable no se
      entrega.
      → **Decidido (2026-09-09): se reescribe el objetivo.** No se corren
      E16/E17 con *baseline* secuencial. El objetivo pasa a decir lo que el
      trabajo hace —reimplementar UnifiedNN y medir el aporte de cada componente
      sobre sus cargas de referencia— **sin prometer reproducir sus cifras**. Y
      «hardware equivalente» se reemplaza por la descripción cuantificada.
      Arrastra a `J09-3` y a `J02-8`.
- [~] **J01-2** *(bloqueante)* → **Diferido por decisión (2026-09-09)**, ver
      `T1.1` y `T1.2`. Sigue abierto y es bloqueante: se acepta a conciencia.
      El documento compilado no dice dónde está el
      código ni los datos
- [>] **J01-3** *(mayor)* El Resumen enuncia una condición de victoria que las → **bucket E**. La condición de victoria, con su celda: «cargas homogéneas que agrupan muchos sub-modelos pequeños de la misma arquitectura», y el 5,8× atado a E06
- [>] **J01-4** *(mayor)* El Resumen y la Introducción sobredimensionan la → **bucket E** + **familia 3**. Mismo criterio: la campaña comparativa es de T4; la L4 va en ablación y cargas de referencia
- [>] **J01-5** *(mayor)* "Condiciones estrictamente controladas" contradice lo → **bucket E**. «condiciones estrictamente controladas» → remitir a §5.1, que **ya tiene la aclaración**
- [>] **J01-6** *(mayor)* La invariancia de la calidad se enuncia como → **bucket E**. Alinear con el reencuadre de `J07-3`: «no degrade de forma medible … en las que entrenan todas las configuraciones hasta el final»
- [>] **J01-7** *(mayor)* Se le atribuye a UnifiedNN el mecanismo que es aporte → **bucket E**. Separar las dos familias: HFTA fusiona operadores, UnifiedNN comparte contexto y *allocator* sin fusionarlos. **Refuerza la contribución**
- [>] **J01-8** *(mayor)* La evidencia empírica de la motivación es sobre nodos → **bucket E**. ⚠️ La mitad ya está: el texto **sí** dice «un único nodo». Faltan dos cláusulas — el paso nodo→dispositivo es supuesto, y el margen de VRAM se midió sobre aceleradores mayores que la T4
- [>] **J01-9** *(mayor)* ⚠️ **VOS·alcance** — El objetivo general no admite → **R24**. **Dos opciones redactadas.** Recomendada: declarar tres preguntas de investigación, que **el Capítulo 5 ya responde**. Falta sólo tu elección → **R26**. **Decidido (2026-09-10): no se hace.** No es convención de una tesina de grado —lo es de *papers* de sistemas—, y **los seis objetivos específicos ya son verificables uno por uno**: ésos son el criterio de cumplimiento que el jurado decía que faltaba
- [>] **J01-10** *(mayor)* La Introducción dice "17 experimentos" donde la comparación cubre 15 → **bucket D**: «17 experimentos» → 15 comparables + 2 de ablación
- [>] **J01-11** *(menor)* El "factor de cinco" del punto de equilibrio no vale contra el secuencial → **bucket D**: el «factor de cinco» separa de las concurrentes, no del secuencial
- [>] **J01-12** *(menor)* Novedad reclamada sobre un hecho conocido → **bucket D**: adoptar la formulación que `related.tex:201-213` ya tiene bien
- [>] **J01-13** *(menor)* El Resumen generaliza el resultado de los *streams* → **bucket E**. «cargas heterogéneas» → «una de las dos cargas heterogéneas evaluadas»
- [>] **J01-14** *(menor)* Precisión de las cifras de MPS en el Resumen ⛓️ **F1** → **bucket E**. Media geométrica junto al máximo, régimen de compilación de cada cifra, y una oración sobre `torch.compile` que hoy falta. **Los números salen de las tablas resumen**
- [>] **J01-15** *(menor)* La estructura anunciada no coincide del todo con la → **bucket E**. **Verificado, fallan las dos partes**: el orden de Preliminares no es el real (MPS es §3.7, no el segundo; carga de datos es §3.3, no el séptimo), y la descripción del Cap. 5 omite §5.7, §5.8 y §5.11
- [>] **J01-16** *(menor)* Defectos formales de los preliminares → **bucket E**. `\listoffigures`, `\listoftables`, `\addcontentsline`, fecha y tildes. ⚠️ **Es maquetación**: va al final, con la compilación de una sola pasada
- [>] **J01-17** *(menor)* ⚠️ **VOS·alcance** — El título promete más de lo que → **R24**. **Dos opciones redactadas.** Recomendada: una línea en la Introducción declarando el uso de «concurrencia» frente a «paralelismo». No cambiar el título → **R26**. **Decidido (2026-09-10): se cambia el título** a «entrenamientos concurrentes», más 7 ocurrencias en el texto. ⚠️ **NO es un barrido**: de las 49 ocurrencias de «paralel\*», la mayoría es uso técnico correcto (SIMT, *workers*, paralelismo de datos/modelos, PipeDream) y cambiarlas introduciría errores. **Pendiente aparte**: si «estimador de paralelismo» se renombra, que arrastra código
- [>] **J01-18** *(menor)* Cita duplicada en la misma oración → **bucket D**: cita duplicada: dejar una

## J02 — Cap. 2 Trabajos Relacionados (pp. 14–19)

- [>] **J02-1** *(bloqueante)* HFTA es el competidor directo del escenario que
      la tesina reclama como aporte, y se lo descarta con un argumento que se
      contradice once líneas después.
      → **Decidido (2026-09-09): no se mide contra HFTA.** A esta altura de la
      campaña no corresponde abrirla. **Lo que sí hay que hacer es reescribir el
      descarte**, porque el actual se contradice: hoy dice que HFTA queda fuera
      por «restricción a *workloads* homogéneos… excluye validación cruzada», y
      once líneas después el capítulo funda su propio aporte en esa misma
      homogeneidad. El argumento defendible ya está en `method.tex:471-481`
      —`vmap` sobre `nn.Module` sin modificar frente a una biblioteca de capas
      fusionadas, y *buckets* parcialmente homogéneos frente a todo-o-nada— y
      pertenece al Capítulo 2. **Va con la salvedad explícita de que es un
      argumento de ingeniería y no reemplaza a una medición.**
- [>] **J02-2** *(bloqueante)* → **R13**. Las cifras atribuidas a Salus no
      existen en el paper.
      → **Una confirmada, la otra sin verificar.** El paper da **3,19×** en
      tiempo de completitud y **7× sobre MPS en utilización de inferencia**: son
      métricas y cargas distintas, y el texto las funde en «entre $2\times$ y
      $7\times$ **en tiempo de completitud**». Eso está mal.
      ⚠️ El «80 % frente al 30 %» **no lo pude verificar**: no está en el resumen
      ni entre las cifras de titular, pero no leí el paper completo. Sospechoso,
      no refutado.
- [>] **J02-3** *(bloqueante)* → **R13**. Dos entradas del `.bib` identifican
      mal el trabajo citado.
      → **`zico`: los tres campos están mal**, verificado contra USENIX. Autores
      **Lim/Ahn/Xiao/Kwon/Jeon** (el `.bib` pone Kim/Jeong/Kim/Park y omite
      uno), título **Efficient GPU Memory Sharing for Concurrent DNN Training**,
      venue **USENIX ATC 2021** y no NSDI.
      → **`salus`: el título no está inventado.** «…Among CNN Applications» es
      el de la **versión de 2018**; la entrada lo empareja con el venue de 2020,
      cuyo título es «…**Primitives for Deep Learning Applications**».
      → **`nnensembles`**: IEEE TPAMI es **revista**, y está como
      `@inproceedings` con `booktitle`, `volume`, `number` y `pages`. Va
      `@article` con `journal`.
- [>] **J02-4** *(mayor)* → **familia 5**. «mecanismos disponibles en producción» excluye a la propia contribución *(la distinción correcta es capa de aplicación contra runtime sustituido)*
- [>] **J02-5** *(mayor)* → **familia 5**. El puente hacia Zico invierte su mecanismo *(la fusión sincroniza lo que Zico necesita desfasado; se reescribe en la dirección opuesta)*
- [>] **J02-6** *(mayor)* → **familia 5**. El puente desde Salus confunde información con mecanismo *(el contexto unificado reemplaza la memory sharing, no el fast job switching)*
- [>] **J02-7** *(mayor)* → **familia 5**. «no pueden interrumpir un job en curso» contradice a §3.6 *(→ «no pueden preemptar en el límite de una iteración»)*
- [>] **J02-8** *(mayor)* → **familia 3**. La "equivalencia" L4 ≈ RTX 4090 y la
      comparación prometida contradicen al Capítulo 5 *(«equivalente» →
      «el más próximo», con el tercio de cómputo declarado; y separar la
      comparación en T4 de las dos heterogéneas en la ablación)*
- [>] **J02-9** *(mayor)* → **familia 5**. La limitación no-preemptiva de UnifiedNN está mal resumida *(remitir a §4.5, donde está bien)*
- [>] **J02-10** *(mayor)* → **familia 5**. §2.4 declara un vacío energético omitiendo a Zeus *(**verificado**: NSDI'23, You/Chung/Chowdhury, 15,3–75,8 %. Requiere entrada nueva en el `.bib`)*
- [>] **J02-11** *(mayor)* → **familia 5**. HFTA: baseline y cifra mal atribuidos *(**verificado**: el 15,13× es **de TPU** y contra «un acelerador por job», no contra secuencial. Falta el número contra MPS)* ⚠️ mis cifras difieren de las del jurado: verificar contra el PDF antes de escribir
- [>] **J02-12** *(menor)* MISO: una media presentada como máximo, y se omite el → **R20**. ⚠️ **No verificada contra el paper.** Va al pase de verificación bibliográfica
- [>] **J02-13** *(menor)* UnifiedNN: el "respectivamente" empareja mal los → **R20**. ⚠️ **No verificada contra el paper.** Va al pase de verificación bibliográfica
- [>] **J02-14** *(menor)* La cifra de MLPerf Power no está en el paper → **R20**. ⚠️ **No verificada contra el paper.** Va al pase de verificación bibliográfica
- [>] **J02-15** *(menor)* Una explicación causal sobre una diferencia que no se → **R20**. ⚠️ **No verificada.** Va al pase de verificación bibliográfica
- [>] **J02-16** *(menor)* Afirmación de no-existencia que sostiene la novedad del diseño cruzado → **bucket D**: acotar la afirmación de no-existencia a «no encontramos trabajos que…»
- [>] **J02-17** *(menor)* Imprecisiones técnicas puntuales → **R20**. ⚠️ **No verificada.** Va al pase de verificación bibliográfica
- [>] **J02-18** *(menor)* Ausencias y falta de un cierre comparativo → **R20**. Ausencias del Cap. 2 (AntMan, Gandiva, `vmap`-ensembling) y tabla comparativa de cierre. ⚠️ **Agrega texto** — decisión pendiente

## J03 — Cap. 3 Preliminares (pp. 20–30)

- [>] **J03-O1** *(bloqueante)* → **R3**. La métrica de eficiencia energética
      está mal definida y contradice al Capítulo 4.
      → **Verificado**: el jurado tiene razón, y el código dice qué lado vale.
      `plotter.py:1493` calcula `total_samples / energy_group` = muestras/J, que
      es lo que dice `method.tex:1264`. **Lo único mal es la oración de
      `prev_concepts.tex:508-510`**; ninguna figura, tabla ni cifra usa la
      fórmula incorrecta.
      **Bajada**: definición operativa $E_{ef} = N/E$ [muestras/J], **sin**
      mencionar throughput — §4.7 ya restringe su utilidad a HPO, y meterlo en
      una definición que §5.4 usa en los quince experimentos es la segunda
      inconsistencia del párrafo. Corregir además la ecuación: dice
      $E=\sum_i P_i \Delta t_i$ y el código hace $\bar{P}\cdot(t_{últ}-t_{prim})$
      (`hardware.py:669-671`); difieren en $n/(n-1)$.
- [>] **J03-O2** *(bloqueante)* → **R2**. §3.10 no documenta el procedimiento de
      medición que el Capítulo 5 dice que documenta *(4 de los 5 datos que pedía
      están verificados en el código; falta sólo la exactitud declarada por
      NVIDIA, que es una cita)*
- [>] **J03-O3** *(mayor)* §3.2 se llama "Entrenamiento de redes neuronales" y → **R21** + **R23**. ⚠️ **Agrega texto** — decisión (a)/(b)/(c). **Borrador de (b) escrito**: autograd en cuatro oraciones, con la retención de activaciones que el Apéndice A necesita → **R23b**. **Corregido por el autor**: §3.2 declara su alcance en la primera oración —«la huella de memoria»— y lo cumple. **Lo que está mal es el título.** Renombrar a «Huella de memoria del entrenamiento» + definir *backward pass* donde ya aparece
- [>] **J03-O4** *(mayor)* La precisión mixta no existe en el Capítulo 3, y el → **R21** + **R23**. ⚠️ **Agrega texto**. **Borrador de (b) escrito**: un párrafo de precisión mixta, con el descarte de actualización que `J10-O1` necesita nombrar → **R23b**. **Corregido por el autor**: ya está definida en `method.tex:741-746`, pero **dentro de §4.5**. **Mover a §3.2**, donde encaja sola —parte a la mitad las activaciones—. **Cero texto nuevo**
- [>] **J03-O5** *(mayor)* El número de VRAM de ResNet-50 contradice los → **R19**. **Verificado, está fuera por un orden de magnitud**: el registro de perfiles mide ResNet-50 en **443–446 MB** en T4 y la tesina dice **5 GB**. De ahí la contradicción con E04/E11
- [>] **J03-O6** *(mayor)* Ray no encaja en la dicotomía que plantea §3.1, y el → **R21** + **R23**. **Borrador escrito**: una oración cerrando §3.1 con el eje ortogonal de orquestación → **R23b**. **Corregido por el autor**: `related.tex:1-6` **ya establece los tres niveles de la pila** y mapean uno a uno con las tres estrategias. **Reemplazar el cierre de §3.1 por ese marco**, que hoy usa una dicotomía que deja a Ray afuera
- [>] **J03-O7** *(mayor)* Ray Tune, que es una de las cuatro estrategias → **R21** + **R23**. ⚠️ **Agrega texto**. **Borrador de (b) escrito**: media subsección de Ray Tune, con el ciclo de pausa/*checkpoint* que ASHA necesita → **R23b**. **El único que suma texto.** Subsección de Ray Tune en §3.8, con la extensión que §3.7 le da a MPS, **y diciendo qué usa cada carga** — `method.tex:272-291` ya lo declara bien, pero §3.8 nunca presenta Tune
- [>] **J03-O8** *(mayor)* La regla de eliminación de HyperBand está mal, y la → **bucket E**. **Verificado**: con $n=10$, $\eta=3$ la fórmula del texto elimina 6 y la estándar 7 → enunciar por sobrevivientes, $\lfloor n_i/\eta \rfloor$. Y los brackets corren **secuencialmente** sobre $s$
- [>] **J03-O9** *(mayor)* `vmap` no despacha "un único kernel", y el argumento → **R19**. `vmap` despacha uno por operador, no «un único *kernel*». Corregir en los dos lugares *(con `J05-6`)*
- [>] **J03-O10** *(mayor)* El *overhead* de lanzamiento de *kernel* está → **R19**. «decenas de µs» sobreestima en un orden de magnitud: son unos pocos. ⚠️ La magnitud sostiene la rama compilada — **conviene medirla en la T4** o citar fuente
- [>] **J03-O11** *(mayor)* → **R1**. CUDA Graphs se presentan como automáticas
      cuando no lo son *(el pasaje de §4.5 que R1 reformula declara la condición
      que la captura exige; §3.10 hereda esa formulación)*
- [>] **J03-O12** *(mayor)* Faltan *guards*, *graph breaks* y recompilaciones; → **R19**. «JIT tracing» → *guards* y *graph breaks*, más las recompilaciones. **La política de caché ya está resuelta en `J04-1`**
- [>] **J03-O13** *(mayor)* → **R1** + `J04-1`. "La amortización del *warm-up*"
      se afirma como necesaria, y no lo es *(el reemplazo de §4.2 enuncia el
      punto de equilibrio con su condición; §3.4 adopta esa formulación)*
- [>] **J03-O14** *(mayor)* §3.7 usa "utilización" con un sentido que §3.1 → **bucket E**. **Verificado** en `:351-352`: suma 40+40=80 % de «utilización agregada», que es espacial, después de que §3.1 la fije como temporal
- [>] **J03-O15** *(mayor)* `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE`: se introduce → **familia 2**. `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` sin semántica en §3.7 *(**no repetirla**: `method.tex:127-129` ya la explica — remitir)*. ⚠️ La medición que pedía el jurado queda sin hacer
- [>] **J03-O16** *(mayor)* «la única observable de ocupación disponible sin → **R19**. **DCGM expone `SM_ACTIVE` y `SM_OCCUPANCY` sin serializar**: acotar a «la única de la instrumentación adoptada» *(con `J09-10`)*
- [>] **J03-O17** *(mayor)* La HPO se clasifica como carga homogénea con una → **bucket E**. **Contradicción interna verificada**: `:238` lista «arquitectura» entre los hiperparámetros y §3.5 clasifica la HPO como homogénea. Acotar el espacio de búsqueda
- [>] **J03-O18** *(menor, mayor si el jurado es de AutoML)* §3.6 confunde → **bucket E**. Separar `search_alg` de `scheduler` y decir cuál usó la campaña
- [>] **J03-O19** *(menor)* `pin_memory=True` por sí solo no solapa la → **R19**. **Verificado y sale a favor**: el código usa `pin_memory` **y** `non_blocking=True` (`training.py:104`, `:254`). Nombrar las dos juntas
- [>] **J03-O20** *(menor)* La definición de ocupación es imprecisa y su segundo → **bucket E**. «*warps* residentes por SM sobre el máximo por SM», y **el segundo ejemplo no se sostiene**: durante la espera de datos no hay *kernels*, así que no hay ocupación que medir
- [>] **J03-O21** *(menor)* Semántica de *streams*: falta lo que §4.5 necesita → **bucket E**. Agregar sincronización por eventos y el hilo de lanzamiento único; definir *stream* una sola vez
- [>] **J03-O22** *(menor)* Objeciones menores acumuladas → **bucket E**. La principal: `:452` dice «matemáticamente equivalente», cierto en aritmética exacta y no en punto flotante. Va con `J10-O3`
- [>] **J03-O23** *(mayor, acumulada)* Ausencias estructurales: jerarquía de → **R21** + **R23**. **Reducido**: sólo la definición de pérdida fusionada. **Se descartan** jerarquía de memoria y *roofline* (el Cap. 5 no los usa) y los modos de cómputo (ya están en §5.1) → **R23b**. **Descartado, verificado.** Nadie usa esos preliminares: `method.tex` cero menciones de jerarquía de memoria o ancho de banda, `experiments.tex` dos y ninguna es análisis. Queda sólo definir *pérdida fusionada* en §3.9

## J04 — Cap. 4 §4.1–4.4, framework y estrategias (pp. 31–37)

- [>] **J04-1** ~~*(bloqueante)*~~ → **mayor**. Ver **R1** y la nota de abajo.
      La caché de compilación de `torch.compile` no se declara, y §4.2 postula
      un mecanismo que es falso.
      → **Verificado (2026-09-09), sale mitad y mitad.** La premisa del jurado
      es **falsa**: `cli.py:278-289` borra la caché de Inductor **por
      invocación** (`shutil.rmtree` con `compile=True`), con comentario
      explícito de que una caché caliente entre corridas *"silently understated
      compile times"*. El sub-item (d) —correr una celda de control con caché
      fría— es **moot**: ya es el comportamiento vigente. Sale de
      `⚠️ VOS·corrida`.
      **Pero la conclusión se sostiene por otra vía**: la caché sí se calienta
      *dentro* de una corrida, y `seq.py:57-65` corre los $K$ jobs **en un mismo
      proceso**. Con carga homogénea el job 1 compila y los 2..$K$ pegan en la
      caché de Dynamo → §4.2 sigue equivocada al decir que el warm-up "se
      acumula linealmente": se paga ~una vez por grafo distinto. Eso explica que
      el punto de equilibrio del secuencial (1008 s) sea *menor* que el de
      MPS/Ray (1322/1325 s), que es lo que el mecanismo declarado no predice.
      **Bajada**: reescribir el párrafo de p. 32 y declarar la política de
      caché (`TORCHINDUCTOR_CACHE_DIR=/tmp/fugue_inductor`, fría por invocación,
      caliente dentro de la corrida).
      → **Ampliado (R4)**: el mecanismo difiere por par de estrategias.
      seq y unificado amortizan por la caché **en memoria** de Dynamo (un
      proceso); MPS y Ray por la caché **FX en disco**, que se activa sólo para
      ellos (`mps.py:118-119`, `ray.py:66-67`). En las cuatro se paga ~una vez
      por grafo distinto, nunca $K$ veces. Ese contraste es otra asimetría de
      configuración sin declarar, de la familia de `N1`.
- [>] **J04-2** ~~*(bloqueante · ⚠️ VOS·corrida)*~~ → **mayor, AUTO**. Ver
      **R4**. El baseline secuencial nunca se caracteriza como configuración, y
      sus propias cifras sugieren que está sub-optimizado.
      → **La corrida que pedía es moot**: el secuencial **ya corre con $w$
      máximo** —8 *workers*, los 8 núcleos del host, en los quince
      experimentos—. No está sub-configurado. Si igual queda limitado por la
      entrada al 49,8 % de utilización, eso es propiedad de la carga, y decirlo
      así es una posición defendible que hoy no está escrita. Queda sólo la
      parte de declararlo en §4.2 y §5.1.
- [>] **J04-3** ~~*(bloqueante)*~~ → **mayor**. Ver **R4**. El grado de
      concurrencia efectivamente alcanzado difiere entre estrategias por diseño
      y nunca se reporta *(verificado: `max_parallel == K` en 412 de 414 filas.
      Las 2 excepciones son E06/Ray compilado, a 13–14 en vez de 15. Queda como
      problema de divulgación, no de validez)*
- [>] **J04-4** *(mayor)* ⚠️ **VOS·corrida** — MPS corre con un handicap → **R22**. **Corrida especificada**: MPS sin tope en E01, E06 y E12, sin compilar, 3 repeticiones = **9 corridas**. Convierte la salvedad de «cota inferior» en número → **R25**. **Decidido: no se corre.** Severidad **media-alta** — deja abierto si el Unificado le gana a MPS en E06 por mecanismo o porque MPS corrió con el 6 % de los SMs. **Salida**: la salvedad en los tres lugares de la familia 2. ⚠️ Y decir que MPS **gana las medianas con el tope puesto**, que es más fuerte → ⚡ **`S1`, decidido (2026-09-10)**: en vez de 9 corridas, un **sondeo de 3** —E01, E06, E12, una corrida cada uno sin tope— **al final de todo**, con umbral declarado de antemano ($3\sigma$: ±4,6 %, ±2,7 %, ±2,9 %). **Las dos salidas cierran el punto**: si supera, la salvedad pasa a cota cuantificada; si no, se declara que un sondeo no detectó efecto. Ver **R25**
- [>] **J04-5** *(mayor)* ⚠️ **VOS·corrida** — Ray, MPS y el Modelo Unificado → **R22**. **Corrida especificada**: «Ray sobre MPS» en un ensamble y un HPO = **2 celdas**. ⚠️ **La más prescindible**: la alternativa ya está decidida en `J06-9` → **R25**. **Decidido: no se corre.** **Salida: ninguna nueva** — ya está en `J06-9`: reformular como comparación entre despliegues completos. Severidad baja → **R27·6**. **El autor tiene razón**: son comparaciones **independientes, no incrementales**, y §5.1 ya lo declara. ⚠️ **Pero `experiments.tex:551` dice «como mecanismo de concurrencia Ray queda por detrás de MPS»** — eso sí atribuye al mecanismo. **Cubierto por `J06-9`**: una oración
- [>] **J04-6** *(mayor)* ⚠️ **VOS·corrida** — El *overhead* que el capítulo → **R22**. **Corrida especificada**: RSS con `psutil`, un grupo por estrategia. ⚠️ **La de mejor relación — minutos**: valida el `150 MB` sin procedencia y arrastra **F2** → **R25**. **Decidido: no se corre.** **Salida**: declarar que el reparto descuenta un *head* medido más un término por actor **asumido**. ⚠️ Impacto acotado: sólo **2 de 414 filas** tienen `max_parallel < K`. Severidad baja para resultados, media para reproducibilidad → **R27·2**. **Procedencia encontrada**: es un **margen de seguridad tras OOM empírico con Ray**, no un número arbitrario. La doc de Ray **no publica valor por actor**, así que no hay contra qué citarlo. **Bajada**: declararlo como decisión, no como constante
- [>] **J04-7** *(mayor)* Asimetría de implementación no declarada entre MPS y → **R20**. Declarar la asimetría MPS/Ray con su costo por *job*, o descontarla al comparar. Hoy vive en una subordinada del Cap. 5
- [>] **J04-8** *(menor)* Contradicción interna sobre qué ocurre entre *jobs* en → **bucket E**. **Mecanismo equivocado, verificado**: `empty_cache()` no se llama en el secuencial, así que no se «libera y realoja» nada. Lo que ocurre —cargar dataset, construir modelo, desarmar el anterior— está cuantificado en `seq.py`: **48 s de 493 s en la mediana**
- [>] **J04-9** *(menor)* "Límite inferior de rendimiento" es falso según los propios resultados → **bucket D**: «límite inferior de rendimiento» → «punto de referencia»
- [>] **J04-10** *(menor)* Bajo MPS no hay "cuota" de VRAM por cliente, y el → **bucket E**. Bajo MPS no hay cuota de VRAM: «*pool* compartido sin partición», y mencionar `CUDA_MPS_PINNED_DEVICE_MEM_LIMIT` como alternativa no adoptada
- [>] **J04-11** *(menor)* La afirmación sobre aislamiento de fallos bajo MPS es más fuerte de lo que el propio §3.7 sostiene → **bucket D**: acotar el aislamiento de fallos a los irrecuperables del dispositivo
- [>] **J04-12** *(menor)* → **R2**. Faltan parámetros de instrumentación
      necesarios para reproducir §4.3 *(verificado y favorable: mismo hilo,
      mismo período de 0,5 s y misma función NVML en las cuatro estrategias)*
- [>] **J04-13** *(menor)* §4.1 promete una ortogonalidad que el propio capítulo → **bucket E**. Matizar la ortogonalidad —el Unificado exige homogeneidad, la carga heterogénea sólo corre bajo él— y mover a §4.1 la salvedad de que utilización y VRAM son de grupo
- [>] **J04-14** *(menor)* El capítulo no separa qué es contribución propia y → **bucket E**. Párrafo de cierre en §4.1: qué se implementó frente a qué se configuró

## J05 — Cap. 4 §4.5–4.7, Modelo Unificado (pp. 37–49)

- [>] **J05-1** *(bloqueante)* «Convergencia idéntica a la aislada» — el cuerpo
      afirma lo que el Apéndice A niega.
      → **Diagnóstico correcto, mecanismo equivocado.** La Tabla A.1 tiene
      **7 filas** (el jurado dijo 6) y pone «Trayectoria del optimizador» en
      *Exactamente igual*, así que **sí respalda** lo que el párrafo de `:1084`
      justifica. Lo que sobreafirma es el salto de vocabulario a «convergencia»
      y «validez de los resultados». `:773` está bien salvo la condición del
      lote, y `:776-780` **ya remite al apéndice correctamente**.
      ⚠️ **Va junto con `J10-O1`**: si el paso del optimizador no es separable
      bajo AMP, la fila *Exactamente igual* de A.1 también sobreafirma y `:1084`
      lo hereda. Mismo defecto en dos niveles.
- [>] **J05-2** ~~*(bloqueante)*~~ → **menor**. Ver **R11**. Nada congela los
      estadísticos acumulados de normalización de un sub-modelo terminado.
      → **El defecto existe** (`unified.py:154-161`, actualización sin $m_i$) y
      **la máscara sí se activa** —24 grupos, contra lo que decía el jurado—.
      → **Pero el efecto es nulo.** Sólo un sub-modelo lo toca: **resnet18 en
      E16**, 20 de sus 120 épocas *(LeNet no tiene BN; resnet50 nunca se
      enmascara; E17 no lleva BatchNorm)*. Y al congelarse **los pesos dejan de
      cambiar**, con lo que los estadísticos del lote son estacionarios y la
      media móvil converge al mismo valor: perturbación chica y **sin sesgo**.
      **El jurado acertó la conclusión con la premisa equivocada.**
      → **Decidido (2026-09-09): se arregla el código, en `fugue` y en
      `chorus`** → **F7**. Verificado que **ningún número publicado cambia**: la
      *accuracy* de E16 no se reporta en ninguna parte —la tabla de ablación no
      tiene columna de *accuracy*— y los estadísticos afectan la evaluación, no
      el cómputo. **No hace falta re-correr.**
      ⚠️ **Y el texto se simplifica**: con el arreglo, la fila «Congelamiento de
      sub-modelos terminados» de la Tabla A.1 **pasa a ser verdadera tal como
      está escrita**. No hay que agregar salvedad; hay que arreglar el
      mecanismo.
- [>] **J05-3** *(mayor)* → **R1**. La rama *compile* depende de un modo de
      `torch.compile` que el documento nunca declara *(verificado:
      `reduce-overhead`, y la captura sí ocurre — la objeción se reduce a
      declararlo)*
- [>] **J05-4** *(mayor)* El estimador de paralelismo se declara transversal → **R20**. **Ya resuelto por `R4`**: `max_parallel == K` en 412 de 414, así que la respuesta cabe en una oración
- [>] **J05-5** *(mayor)* El Apéndice A prueba la alineación de índices para un → **bucket E**, va con **`J10-O5`**. El apéndice extiende la Prop. A.4 a etiquetas apiladas y §4.5 declara qué ruta toma cada carga. Más: en validación cruzada **el *loader* no se comparte**, hoy escondido en una subordinada
- [>] **J05-6** *(mayor)* «Un único *kernel* batched» y «un único dispatch → **bucket E**. «un único *kernel* batched» → «un único *dispatch* por operación en lugar de $K$», en `:628`, `:638`, la Fig. 4.4 y la Tabla 4.1
- [>] **J05-7** *(mayor)* → **R8**. El escalado dinámico de la pérdida (AMP)
      acopla a los sub-modelos y no está en el inventario *(la cláusula de la
      celda de A.1 lo incorpora: escalador único por *bucket*, un desborde
      saltea el paso de todos)*
- [>] **J05-8** *(mayor)* §4.6 presenta como modelo lo que es una heurística sin → **bucket E**. **$\alpha$ verificado: 0,95** (`ram_safety`/`vram_safety`). Darlo, dar la tercera restricción, «acopladas por $w$», y presentar $(k^*,w^*)$ como la heurística que es
- [>] **J05-9** *(mayor)* §4.7 define métricas de nivel de *job* que bajo → **R20**. Marcar qué métricas de *job* valen bajo qué estrategia, y remitir a §5.1 en vez de contradecirla
- [>] **J05-10** *(mayor)* $T_{\text{group}}$ no está definido de forma no → **R20**. **Verificado**: el reloj arranca después del arranque de cada estrategia. En Ray, `ray.init()` es **por grupo** y queda fuera de $T_{group}$ — exclusión que lo favorece y no está declarada
- [>] **J05-11** *(mayor)* «Las cuatro estrategias procesan exactamente las → **R20**. **Ya cuantificado en `J10-O9`**: 80 muestras en E01, 0,16 %. Reportar `total_samples`, que el CSV ya trae
- [>] **J05-12** *(mayor)* El ahorro de trabajo del DataLoader compartido es un → **familia 4**. El ahorro del *loader* es un mecanismo alternativo que no se separa *(§4.5 enumera tres razones y **no lo incluye**; §5.3 lo trata como decisivo)*
- [>] **J05-13** *(menor)* Dos citas no sostienen lo que se les atribuye → **R20**. ⚠️ **No verificada.** Dos citas que no sostienen lo que se les atribuye. Va al pase bibliográfico
- [>] **J05-14** *(menor)* Colisiones de notación entre ecuaciones vecinas y con → **bucket E**. Renombrar el momento de BatchNorm, definir $B$ antes de la ec. (4.2), unificar el símbolo del lote *(con `J10-O10`)*
- [>] **J05-15** *(menor)* El *paper* de referencia es un preprint y sus números → **R20**. ⚠️ **No verificada.** El *paper* de referencia es preprint y sus cifras se citan ambiguamente
- [>] **J05-16** *(menor)* La descripción de la precisión mixta mezcla dos → **bucket E**. Separar el esquema general de precisión mixta de su realización en PyTorch
- [>] **J05-17** *(menor)* Dos afirmaciones circulares o autoevidentes → **bucket E**. «`vmap` no aplica, por construcción»; y en p. 46 remitir a §5.2
- [>] **J05-18** *(menor)* La gestión de optimizadores queda descrita de forma → **Verificado, y el jurado partía de una premisa falsa.** `_build_bucket_optimizer` (`unified.py:674-682`) construye **un optimizador por *bucket* con *kernels* fused/foreach**: un solo *param_group* cuando los sub-modelos comparten hiperparámetros y presupuesto, y el vectorizado cuando difieren. **El paso sí se fusiona.** Lo que está mal es la descripción de §4.5, que sugiere $K$ llamadas separadas — eso sí reintroduciría el costo que `vmap` elimina. **Bajada**: describir lo que el código hace
- [>] **J05-19** *(menor)* → **R2**. No se declara cómo se maneja la
      aleatoriedad bajo `vmap` *(es `randomness="different"`, `unified.py:476`)*

## J06 — Cap. 5 §5.1–5.3, diseño y tiempo (pp. 50–63)

- [>] **J06-1** ~~*(bloqueante)*~~ → **mayor**. Ver **R4**. La concurrencia
      efectiva y la configuración del DataLoader nunca se reportan, y no son las
      mismas entre estrategias *(la concurrencia sí es la misma —412/414—; la
      configuración del DataLoader **no**, y ahí el jurado tenía razón: es `N4`.
      Host de 8 núcleos, dato que tampoco está en §5.1)*
- [>] **J06-2** *(bloqueante)* → **R6**. Ninguna tabla reporta dispersión, y el
      texto ordena estrategias con márgenes de 0.2 %–1 %.
      → **Parcialmente exagerado**: CV mediana 1,25 %, y **27 de 30
      ordenamientos entre estrategias aguantan** el ruido. No es sistemático.
      **Pero los 3 que fallan hay que corregirlos** (E07/F, E09/F, E15/F,
      todos MPS-vs-Ray), y el caso E04 que citó —1021 vs 1023— **es correcto y
      no era lo que parecía**: no compara estrategias, compara MPS compilado
      contra MPS sin compilar, 1,4 s de diferencia contra sd 5,2.
      El pedido de fondo —publicar dispersión— **queda en pie y es barato**: el
      dato está en las 3 repeticiones de cada celda. ⛓️ **F3** (es código).
- [>] **J06-3** *(mayor)* El denominador del *speedup* cambia dentro de §5.3 sin ⛓️ **F1** → **R15**. **El jurado se equivocó**: el epígrafe **sí** declara el denominador («de su misma configuración»), y los nueve recuentos reproducen exacto. **Y la conclusión aguanta con los dos denominadores**. Queda: declarar que Ray usa el mejor planificador, y repetir el denominador en el cuerpo
- [>] **J06-4** *(mayor)* ⛓️ **F1**. La fila "Ray" de la Tabla 5.2 es el máximo
      sobre cuatro planificadores, elegido por experimento, y el epígrafe no lo
      dice *(mismo mecanismo que `J07-10`: lo arregla el mismo cambio)*
      → **Agravado (R6)**: **6 de 8 elecciones de planificador están decididas
      por ruido** —en E14 sin compilar el margen es 0,5 s contra sd 26,4, y en
      E13 el ganador se da vuelta según se compile—. Un máximo sobre cuatro
      estimaciones ruidosas está **sesgado hacia arriba** por construcción:
      la fila «Ray» es optimista por *winner's curse*, además de incomparable.
- [>] **J06-5** *(mayor)* La ley de escala $K^{0.54}$ la sostiene un solo ⛓️ **F1** → **R14**. **El jurado se equivocó: reproduce exacto** ($\alpha=0{,}54$). Lo frágil es otra cosa — $R^2=0{,}35$, y **sin E06 cae a 0,22 con IC que incluye el cero**, con lo que deja de escalar mejor que Ray
- [>] **J06-6** *(mayor)* Error de hecho en el criterio de selección: E08/E10 no comparten *dataset* → **bucket D**: **error de hecho**: E08/E10 están sobre CIFAR-100 y CIFAR-10, no difieren sólo en $K$
- [>] **J06-7** *(mayor)* El contraste E05/E04 no mide "tamaño del modelo": → El contraste E05/E04 cambia tarea, modalidad, familia y *dataset*, no sólo tamaño. Definir la clase de tamaño con una cifra —parámetros y pico de VRAM, que **el registro de perfiles ya tiene**— y reconocer que el único contraste limpio es E12/E13
- [>] **J06-8** *(mayor)* No hay control ni mención del régimen térmico, del → **bucket E**. Declarar orden de corridas, reloj y calentamiento. **Si fue agrupado por estrategia, decirlo y listarlo como amenaza** — más defendible que el silencio
- [>] **J06-9** *(mayor)* §5.3 saca la conclusión que §5.1 declaró inválida → **bucket E**. Reescribir MPS-vs-Ray como comparación entre despliegues completos, que es como §5.1 la define
- [>] **J06-10** *(mayor)* El tope de SMs por cliente MPS no se menciona en §5.1 → **familia 2**. El tope de SMs no se menciona en §5.1 *(cláusula en «Modo de cómputo del dispositivo», que ya describe la asimetría)*
- [>] **J06-11** *(menor)* El "factorial completo de $4\times2\times15$" no es completo ni cierra con las 504 corridas → **bucket D**: **desglose verificado de las 504**: seq 90 · MPS 90 · Ray 66+96 · Unificado 162
- [>] **J06-12** *(menor)* La explicación de E03 no ordena su propio par → La explicación de E03 no ordena su propio par. Atribuir la mejora a la eliminación del sobrecosto de `vmap` a $K$ bajo, **que es lo que la ablación muestra** (E01, $K=3$: vmap cuesta 10 %), y no a la duración
- [>] **J06-13** *(menor)* "La poda aporta entre un 20 y un 30 %" no cubre los casos citados → **bucket D**: **verificado**: E12 da 29,5 % y E15 **18,5 %** → el rango es «entre 18 y 30 %»
- [>] **J06-14** *(menor)* Errores y huecos menores de presentación → **bucket E**. Huecos menores de presentación
- [>] **J06-15** *(menor)* En ensamble, el Modelo Unificado no hace exactamente → **familia 4**. En ensamble el Unificado no hace el mismo trabajo que el *baseline* *(acotar en §5.3.1: el ahorro del *loader* se paga en §5.7)*

## J07 — Cap. 5 §5.4–5.7, energía, VRAM, utilización, calidad (pp. 64–83)

- [>] **J07-1** ~~*(bloqueante)*~~ → **mayor**. Ver **R5**. La conclusión
      "concurrir no hace que la placa tire más" no se distingue de un techo de
      potencia del dispositivo.
      → **La alternativa del jurado no se sostiene.** Calculado sobre los 432
      grupos en T4: la clase grande converge a **63–64 W contra un TDP de
      70 W** (90–92 %), y el máximo de todo el banco es **67,1 W — nunca llega
      al límite**. Una placa clampeada da una línea plana en el tope, no una
      media 6 W por debajo. La convergencia es resultado, no artefacto.
      Además el texto **ya reporta** la separación en pequeños (`:747-755`:
      1,46× Ray, 1,25× MPS, 1,05× Unificado), que mis cifras confirman.
      **Queda sólo la divulgación**, y hacerla juega a favor: publicar potencias
      absolutas y el TDP convierte la objeción en defensa. ⛓️ **F4** (es código).
- [>] **J07-2** *(bloqueante)* → **R2**. La instrumentación de energía no está
      documentada al nivel que sus conclusiones exigen *(mecanismo, intervalo,
      función NVML y límite del sistema verificados; queda sin verificar que dos
      lecturas consecutivas no se repitan — el CSV guarda resúmenes)*
- [>] **J07-3** *(bloqueante)* ⛓️ **F5** → **R7**. §5.7 concluye invariancia
      donde solo hay ausencia de detección, y las desviaciones detectadas tienen
      todas el mismo signo.
      → **Tres de cuatro reclamos son ciertos; el del signo es falso.** «El
      apartamiento tampoco tiene signo» (`:1159`) habla de la rama **compilada**,
      donde los datos confirman ambos signos (4 negativas, 3 positivas). Y para
      la rama sin compilar el texto **ya dice la dirección** (`:1117`: «las tres
      estrategias **pierden** entre 0,7 y 1,4 puntos»).
      **Lo que sí hay que ceder** es el marco: el título y la conclusión
      prometen invariancia y la evidencia sostiene no-degradación detectable.
      **Lo que juega a favor**: corregir la banda baja las detecciones de 10 a 5
      (**F5**).
- [>] **J07-4** ~~*(bloqueante · ⚠️ VOS·corrida)*~~ → **mayor, AUTO**. Ver
      **R12**. El resultado de calidad no cubre el mecanismo donde el atajo
      sería real: la diversidad del ensamble.
      → **El camino barato está cerrado**: no hay `torch.save` en el código, no
      se persisten pesos ni predicciones, y el CSV guarda sólo escalares por
      trabajo. Medir el comité exigiría **reentrenar** los seis ensambles.
      → **Pero el argumento ya está escrito**, en `appendix.tex:326-341`: el
      mecanismo, el signo («no puede mejorar al comité») y la admisión de que
      «ninguna medición del Capítulo 5 es sensible a esa pérdida».
      **El defecto es de ubicación**: §5.7 no menciona la diversidad ni una vez.
      **Arreglo**: una cláusula con el puntero al apéndice.
- [>] **J07-5** *(mayor)* El texto de §5.6 y la Tabla 5.8 reportan estadísticos → **R17**. **Confirmado**: el texto da **medias** (8 de 9 al decimal) y la Tabla 5.8 **medianas** (su leyenda lo dice). Y en MPS **el orden Ens/CV se invierte** entre uno y otro
- [>] **J07-6** *(mayor)* Los agregados por clase de tamaño de §5.4 y §5.6 se → **R17**. Mismo defecto sobre otro eje: agregados por clase sobre subconjuntos de once o quince sin declararlo. **Es la población indefinida de `J08-1`**
- [>] **J07-7** *(mayor)* La Figura 5.18 impresa no es la que describen su ⛓️ **F6** → **R9**. **Confirmado, y es el mismo defecto que `J08-1`**: el epígrafe dice «un panel por clase de tamaño… los mismos ejes en los tres», la figura tiene **un panel**, dice **(n=15)** y el texto cita **once**. `:998` llega a describir el recorrido «panel a panel»
- [>] **J07-8** *(mayor)* Los exponentes de las leyes de escala se reportan sin ⛓️ **F1** → **R14**. Los seis exponentes reproducen exacto. **Las de memoria son sólidas** ($R^2$ 0,83 y 0,69); **las de tiempo no** (0,08 · 0,29 · 0,35). Reportar IC, $R^2$ y $n$, y la sensibilidad a E06
- [>] **J07-9** *(mayor)* ⛓️ **F1** → **R3**. La recomendación práctica de §5.4
      sobre HPO contradice los números que la propia sección acaba de dar *(el
      jurado ya lo tenía bien: `samples/J` es diagnóstico del mecanismo, no
      criterio de selección — justamente porque normaliza la poda. La redacción
      está decidida, pero §5.4 cita números de tablas que F1 regenera)*
- [>] **J07-10** *(mayor)* ⛓️ **F1** → **R3**. La columna HPO de las Tablas
      5.6–5.8 agrega Ray con el planificador que poda, que la misma sección
      declara no comparable.
      → **Analizado (R3), decidido arreglar el código.** Verificado y reformulado: no es que
      agregue el que poda, es que `_one_scheduler()` (`summaries.py:175-187`)
      **selecciona por $T_{group}$ y reporta energía**. Dos opciones:
      **(a)** arreglar el código —dos filas de Ray, el patrón que
      `_INTEGRAL_ROWS` ya usa— y regenerar las tablas. **Cuidado**: cambia
      números que el texto de §5.4 y §5.10 cita, y es cambio en `fugue` +
      copia manual a `paper/src/`, o sea dos commits en dos repos.
      → **Decidido (2026-09-09): se arregla el código.** Ver **F1**. Va con el
      resto de los arreglos de `fugue`, en una sola tanda, con regeneración de
      figuras y tablas.
- [>] **J07-11** *(mayor)* → **R4**. El grado de concurrencia efectivo ($k^*$)
      no se reporta en ninguna parte *(lo cubre la misma oración de §5.1 que X1:
      `max_parallel == K` en 412 de 414 filas)*
- [>] **J07-12** *(mayor)* Qué se mide como "pico de VRAM" está → **R2**. **Ya verificado**: es `nvmlDeviceGetMemoryInfo(...).used`, máximo sobre muestras a 0,5 s, *device-wide*. **Los dos sesgos que anticipó el jurado están confirmados**. Falta el contraste contra `max_memory_reserved()`, que necesita corrida
- [>] **J07-13** *(mayor)* "Es ahí donde la ganancia se agota" es exactamente la → **bucket E**. «es ahí donde la ganancia se agota» es la inferencia que §5.6 prohíbe → «la ocupación temporal ya no deja ver el margen restante»
- [>] **J07-14** *(menor)* La extrapolación "el doble de configuraciones" contradice la ley de escala de la propia sección → **bucket D**: derivar del exponente ajustado o declararla cota grosera
- [>] **J07-15** ~~*(menor)*~~ → **mayor**. Ver **R2**. El $r=0.89$ entre
      log-energía y log-tiempo es casi una identidad algebraica *(confirmado y
      agravado: $E = \bar{P}\cdot T$ por construcción, así que
      $\log E = \log\bar{P} + \log T$ **exactamente**. No es «casi»)*
- [>] **J07-16** *(menor)* ⛓️ **F3**. Las barras de error de las Figuras
      5.7–5.9, 5.11–5.13 y 5.16–5.19 nunca se definen
- [>] **J07-17** *(menor)* La Tabla 5.9 argumenta contra una dispersión que no ⛓️ **F3**. La Tabla 5.9 argumenta contra una dispersión que no reporta — **F3 la agrega**. Y reformular la explicación de régimen como hipótesis: «la redundancia del espacio de búsqueda, que en este banco covaría con $K$»
- [>] **J07-18** *(menor)* Imprecisiones técnicas en la explicación del → **bucket E**. «selección no determinista de algoritmos de convolución y reducciones con atómicas»; y «indistinguibles en las métricas registradas»
- [>] **J07-19** *(menor)* El protocolo de semillas de las tres repeticiones → **R2**. El CSV trae `seed` por trabajo: **el dato existe**. Declarar si se fijan o se varían entre repeticiones y si la $i$-ésima de cada estrategia usa la del *baseline*
- [>] **J07-20** *(menor)* Detalles menores de redacción técnica → **bucket D**: «los tensores del *dataset*»

## J08 — Cap. 5 §5.8–5.11, compile, ablación, síntesis (pp. 80–94)

- [>] **J08-1** ~~*(bloqueante)*~~ → **mayor**. ⛓️ **F6** → **R9**. El párrafo
      central de la síntesis no se puede verificar contra ninguna tabla, y la
      figura que invoca no muestra lo que dice.
      → **La acusación grave es falsa**: reproduje los cuatro números
      **exactamente** (rama sin compilar, E01–E11), incluido el «4,7× en los dos
      casos». No están en las Tablas 5.11 ni 5.7 porque ésas agregan distinto.
      **Pero hay algo peor que el jurado no vio**: el párrafo **contradice a la
      Tabla integral de su propia sección**. La tabla da, para el Unificado sin
      compilar, VRAM $1{,}06$ con rango $[0{,}68,\ \mathbf{1{,}82}]$; el párrafo
      dice «en ninguno pasa de $1{,}47\times$». **La tabla usa quince
      experimentos y el párrafo once**, y ninguno lo declara.
      **Quedan además**: la rama sin declarar —compilando el Unificado pasa de
      1,14 a 1,66 de mediana— y la figura de un panel donde el texto describe
      tres.
      **Arreglo**: que el párrafo cite los números de la Tabla integral en vez
      de tener los suyos. Quita texto y elimina la contradicción.
- [>] **J08-2** *(mayor)* ⚠️ **VOS·corrida** — El costo de compilación nunca se → **R22**. **Corrida especificada**: cronometrar la primera iteración por estrategia. Da $C$ medido en vez de inferido — **la magnitud central de §5.8** → **R25**. **Decidido: no se corre.** Pero **es parcialmente recuperable**: $\Delta$ es cota inferior de $C$, y el CSV da **+106 s en E07** secuencial. **Salida**: declarar que $C$ se infiere, y agregar la cota. Severidad baja con eso → **R27·3**. ⚠️ **Corrección mía**: §5.8 **sí mide** —regresa el cociente contra la duración y lee el punto de equilibrio de la posición vertical—. La tesina **no reporta $C$ en segundos**, reporta puntos de equilibrio, que salen de datos medidos. **Queda una palabra**: `:1298` llama «tamaño del costo fijo» al desplazamiento vertical, que en rigor es el punto de equilibrio. **Baja de mayor a menor**
- [>] **J08-3** *(mayor)* → **R1** + `J04-1`. El mecanismo declarado no explica
      la posición del ejecutor secuencial, y los datos lo contradicen *(es la
      misma causa: el warm-up no se paga $K$ veces. El reemplazo de
      `experiments.tex:480` lo corrige en §5.3, y §5.8 hereda)*
- [>] **J08-4** *(mayor)* §5.9 lee su propia tabla como si fuera marginal cuando → **R16**. **Confirmado y exacto**: la Tabla 5.10 es acumulada. En E06, compilar sobre vmap da $1{,}41/1{,}58$ = **cuesta 10,8 %**, y `:1349` en §5.8 dice «cuesta un 11,4 %». §5.9 lo llama «aporta $1.41\times$». **Misma medición, signo opuesto**. Revisar también E15 y E01 del mismo párrafo
- [>] **J08-5** *(mayor)* Las tres "leyes de escala" son el resultado central ⛓️ **F1** → **R14**. «Resultado central declarado»: **conviene bajarle el tono** — las tres de memoria lo aguantan, las tres de tiempo no. Y las de Ray se ajustan sobre el mejor planificador por celda, así que heredan el *winner's curse* de F1
- [>] **J08-6** *(mayor)* → **R1**. El confundido `+compile` / `−streams` se
      declara en §5.8 y se abandona en §5.10 y §5.11 *(reencuadre: no es
      descuido del diseño, es inseparable por construcción — cudagraphs y
      side-streams son incompatibles. No hay celda que lo desacople)*
- [>] **J08-7** *(mayor)* Los puntos de equilibrio se reportan con precisión que ⛓️ **F1** → **R14**. Los puntos de equilibrio con precisión que el ajuste no tiene. **Mismo remedio que las leyes**: IC por *bootstrap*, y decir de qué modelo salen
- [>] **J08-8** *(mayor)* Los regímenes de §5.11 no son una partición y dos de → **bucket E**. Los regímenes no son partición: ordenarlos por prioridad, umbrales con cifras, y compilar **como paso de la guía**
- [>] **J08-9** *(mayor)* El régimen "modelos grandes" se enuncia y se refuta a → **bucket E**. **Verificado**: el régimen «modelos grandes» se refuta tres oraciones después —«el criterio no es el tamaño sino el producto entre tamaño y $K$»—. Renombrarlo por su criterio real
- [>] **J08-10** *(mayor)* Dos afirmaciones técnicas incorrectas sobre MPS, en → **bucket E**. **MPS existe desde Kepler**; Volta+ agrega aislamiento de direcciones, 48 clientes y contención de fallos. Degrada la objeción pero **el servidor sigue siendo punto único de falla**
- [>] **J08-11** *(mayor)* Las tres cuotas de varianza de §5.8 no son una → Las tres cuotas de varianza no son una descomposición: **declarar el método**, y si son univariadas decirlo con esas palabras, o usar una medida que sí reparta
- [>] **J08-12** *(mayor)* ⚠️ **VOS·corrida** — La condición de aplicabilidad de → **R22**. **Corrida especificada**: contador alrededor del `next()` en E16, o E16 con datos precargados. Sostiene o descarta la explicación de los *streams* → **R25**. **Decidido: no se corre.** **Salida**: presentar la explicación de los *streams* como hipótesis compatible con las cifras de utilización, no como mecanismo medido. Severidad baja-media → **R27·4**. **Hipótesis del autor**: la diferencia viene de la **variedad de arquitecturas** entre los modelos, no sólo de la ocupación. Se declara como tal y **queda como línea de estudio**
- [>] **J08-13** *(menor)* ⚠️ **VOS·corrida** — La ablación no puede identificar → **R22**. **Corrida especificada**: *Baseline*+*Compile* y *Baseline*+*Streams* en E06 y E15 = **4 celdas**. Identifica la interacción vmap × compile → **R25**. **Decidido: no se corre.** **Salida**: declarar que el árbol de ablación no identifica la interacción vmap × compile, por falta de la celda *Baseline*+*Compile*. Severidad baja → **R27·5**. **No se declara.** Una vez que `J08-4` corrige §5.9 a aporte **marginal**, el texto **no afirma nada sobre compilar sin vectorizar** — sin sobreafirmación no hace falta salvedad
- [>] **J08-14** *(menor)* Lo que el Modelo Unificado comparte —contexto CUDA y → **familia 4**. Lo que el Modelo Unificado comparte nunca se abla *(cláusula en §5.11: la partición entre contexto, *loader* y vectorización no está medida)*
- [>] **J08-15** *(menor)* La proyección de "veinticuatro grupos" ignora el → **bucket E**. Acotar la proyección de «veinticuatro grupos» con el presupuesto de *workers* y RAM del anfitrión
- [>] **J08-16** *(menor)* Numéricos sueltos que no cierran contra las tablas → **R18**. **Dos de tres son falsa alarma**: el 10 % de E01 cita la fila Vmap correcta, y el rango 1,51–2,83 **reproduce exacto**. Queda **una palabra**: `:1627` llama «orden de magnitud» a $2.25\times$
- [>] **J08-17** *(menor)* La Tabla 5.10 y la Fig. 5.26 no se leen solas ⛓️ **F6**. La Tabla 5.10 y la Fig. 5.26 no se leen solas *(la tabla es un árbol acumulado y no lo dice — va con `J08-4`)*
- [>] **J08-18** *(menor)* Referente invertido al cerrar la síntesis → **bucket D**: referente invertido: «en contra de las otras dos»

## J09 — Cap. 6 Conclusiones (pp. 95–100)

- [>] **J09-1** *(bloqueante)* → **R10**. El mensaje central enuncia el criterio
      de selección que §5.11 declara equivocado, y lo respalda con dos máximos
      de una única celda.
      → **Confirmado en los tres puntos.** `experiments.tex:1856` dice literal
      «la elección **no es el tamaño del modelo** sino el producto entre tamaño
      y $K$». Los dos números son la misma celda: **5,78× y 6,11×, ambos E06 /
      Unificado / sin compilar**. Y **MPS nunca pasa de 2,48×** en tiempo ni de
      2,21× en energía. El cierre nombra a MPS primero y remata con cifras que
      son del Unificado.
- [>] **J09-2** *(mayor)* La poda propuesta para el Modelo Unificado no ahorra → **bucket E**. **La poda propuesta no ahorra**: §5.9 dice que los enmascarados siguen ejecutando *forward* y *backward*. Reformular como problema abierto, con las dos vías, y sustituir «multiplicativa»
- [>] **J09-3** *(mayor)* → **familia 3**. La contribución 3 anuncia una
      evaluación sobre las cargas de referencia de UnifiedNN que el Capítulo 5
      no realiza *(«se lo evaluó… en hardware equivalente» → «se lo midió… en
      una GPU de la misma arquitectura y VRAM, con cerca de un tercio de su
      cómputo». Un solo reemplazo cierra también `J09-13`)*
- [>] **J09-4** *(mayor)* → **familia 3**. Toda la comparación entre estrategias
      corre sobre una sola GPU, y la contribución 1 sugiere lo contrario
      *(«sobre hardware T4 y L4» → «sobre una T4, con las cargas heterogéneas y
      la ablación sobre una L4»)*
- [>] **J09-5** *(mayor)* Afirmaciones de robustez de MPS y de huella de memoria → **bucket E**. «MPS es la más robusta» y «no crece con $K$» valen **sólo sin compilar**: agregar la condición en las dos
- [>] **J09-6** *(mayor)* La ventaja de Ray en HPO se reporta tres veces sin su → **bucket E**. La ventaja de Ray en HPO, tres veces sin su costo de 3–7 pp de *accuracy*. Y acotar la contribución 2 a las estrategias **de concurrencia**
- [>] **J09-7** *(mayor)* La salvedad del tope de SMs de MPS se declara pero no → **familia 2**. La salvedad del tope no se propaga al veredicto de la tabla *(cláusula en `conclusions.tex:24-26`; hoy vive setenta líneas más abajo)*
- [>] **J09-8** *(menor)* El mecanismo de la fusión se enuncia de dos formas → **familia 4**. El mecanismo de la fusión omite la condición que lo deshace *(agregar «y a que los sub-modelos consuman la misma partición»)*
- [>] **J09-9** *(menor)* → **R1** + `J04-1`. El «hallazgo» sobre la tasa de
      amortización es un no-rechazo, y el capítulo tira el número que sí está
      establecido *(«hallazgo» → «constatación», y dar los cuatro puntos de
      equilibrio, que es lo que sí se sostiene)*
- [>] **J09-10** *(menor)* La afirmación técnica sobre la que descansa el → **bucket E**. **`ncu` serializa y por eso no sirve para *wall-clock*; DCGM muestrea sin serializar**. Convertirlo en parte del plan *(con `J03-O16`)*
- [>] **J09-11** *(menor)* El 80 % de solapamiento entre pliegues es el número equivocado para lo que la oración enuncia → **bucket D**: el número correcto es «cada muestra entrena en cuatro de los cinco pliegues»
- [>] **J09-12** *(menor)* → **R13**. Entrada bibliográfica de Zico incorrecta,
      y atribución conjunta que no corresponde a los dos sistemas *(la entrada
      corregida está en R13; falta desdoblar la atribución conjunta en el texto
      de conclusiones)*
- [>] **J09-13** *(menor)* → **familia 3**. La ablación cubre menos de lo que la
      contribución 3 dice *(se acota en el mismo reemplazo de `J09-3`: «sobre
      seis de los diecisiete experimentos, con dos corridas por configuración»)*
- [~] **J09-14** *(menor)* → **Diferido por decisión (2026-09-09)**, ver `T1.1`.
      `src/publications.tex` no está incluido en el
      documento, y con él se cae el único puntero al artefacto
- [>] **J09-15** *(menor)* Dos afirmaciones sobre las que conviene marcar el → **bucket E**. Marcar el estatus epistémico: la primera como hipótesis, y en la segunda decir qué se mediría primero

## J10 — Apéndice A + Bibliografía (pp. 101–110)

- [>] **J10-O1** *(bloqueante)* → **R8**. El apéndice nunca prueba que el **paso
      del optimizador** sea separable, y con AMP no lo es.
      → **Confirmado en el código.** La Prop. A.4 prueba que *sumar* no reescala
      el gradiente, no la separabilidad del paso. Y `unified.py:972-976` crea
      **un solo `GradScaler` por *bucket***: un desborde en cualquier sub-modelo
      saltea el paso de los $K$. **15 de 17 experimentos usan AMP** — el número
      del jurado es exacto.
      **Bajada mínima**: una cláusula en la celda de A.1 que ya existe, sin
      proposición nueva.
- [>] **J10-O2** *(mayor)* → **R8**. La Proposición A.4(3) es falsa: bajo AdamW
      el decaimiento desacoplado **no** rompe la invariancia.
      → **Confirmado.** Con $\varepsilon=0$ la dirección de Adam es invariante
      al escalado y el decaimiento es idéntico en ambas formulaciones: el paso
      completo es el mismo. El motivo que la proposición da como causa de que la
      invariancia se pierda es justamente el que hace que se preserve.
      ⚠️ **La decisión de diseño no cambia**: sumar sigue siendo correcto por el
      punto (1), donde SGD sí se rompe. Falla el enunciado, no el diseño.
- [>] **J10-O3** *(mayor)* A.7 se declara exhaustiva y omite la única diferencia → **R18**. **Confirmado**: A.7 dice «quedan tres diferencias» y **omite el orden de reducciones bajo `vmap`, que es la única que la tesina mide** (0,08 pp). Agregar un cuarto bloque a la Tabla A.1. ⚠️ **Fortalece el apéndice** *(con `J03-O22`)*
- [>] **J10-O4** *(mayor)* → **R2**. La Observación A.8 afirma independencia de
      las máscaras de *dropout* sin decir de qué configuración depende *(depende
      de `randomness="different"`, que es lo que efectivamente se usa)*
- [>] **J10-O5** *(mayor)* La Proposición A.4 asume etiqueta compartida, y así → **R18**. **Confirmado**: `prop:apx:idx` prueba el emparejamiento **sólo para etiqueta compartida**, así que **no cubre E07–E11**. Enunciarla sobre $Y$ aplanado *row-major* y dejar `y.repeat(K)` como caso particular. Dos líneas *(con `J05-5`)*
- [>] **J10-O6** *(mayor)* → **R11** + **F7**. El mecanismo de congelamiento que
      A.6 justifica no es el que §4.5 dice implementar, y la "verificación" no
      tiene referencia *(con F7 el mecanismo pasa a ser el descrito; queda
      pendiente citar el artefacto de tests)*
- [>] **J10-O7** *(menor)* "Nueve pasos adicionales con el último gradiente" subestima el efecto en un orden de magnitud → **bucket D**: «nueve pasos del tamaño del último», y $\approx90$ en régimen estacionario — **refuerza el argumento**
- [>] **J10-O8** *(menor)* A.3 afirma que el único estado mutable del *forward* → Contradicción interna del apéndice: A.3 dice que el único estado mutable del *forward* son los *buffers* de normalización y A.8 dice lo contrario. Acotar A.3 a «del que depende el valor de $\mathcal{L}_i$ como función de $\theta_i$»
- [>] **J10-O9** *(menor)* La Proposición A.9 acota donde el valor exacto es trivial, y el "peor caso del banco" se afirma sin números → **bucket D**: **valor exacto verificado**: 80 muestras en E01 = 0,16 %, contra la cota de 0,25 %
- [>] **J10-O10** *(menor)* Notación: colisiones con el Capítulo 4 y dentro del → **bucket E**. Notación consistente con el Cap. 4, renombrar el primer momento de Adam, definir $C$, y copiar literalmente la clave de §4.5 *(con `J05-14`)*
- [>] **J10-O11** *(menor)* La descomposición de diversidad se atribuye a una → **R20**. ⚠️ **No verificada.** La descomposición de diversidad se atribuye a una cita que puede no contenerla (Krogh & Vedelsby)
- [>] **J10-O12** *(menor)* → **R13**. Bibliografía: una entrada que no resiste
      verificación, dos mal tipadas, una huérfana y convenciones inconsistentes.
      → **Verificado y resuelto lo principal**: `zico` corregida contra USENIX,
      `salus` con el título de 2020, `nnensembles` a `@article`.
      **Queda mecánico**: `gilman2021concurrency` sin `howpublished`, borrar
      `wilke2019fundamentals` si sigue huérfana, y unificar fecha de acceso en
      las once URLs.

---

## Preguntas de defensa

Destiladas de las ~50 que propusieron los jurados. Estas son las que duelen.

- [ ] **P1** ¿Cuál fue la concurrencia efectiva $k^*$ en cada celda? ¿MPS y Ray
      corrieron los $K$ trabajos juntos, o en tandas?
- [ ] **P2** ¿Con cuántos *workers* corre el secuencial? Con 49,8 % de
      utilización, ¿el baseline está limitado por la GPU o por el DataLoader?
- [ ] **P3** ¿Cuánto del *speedup* del Modelo Unificado es compartir contexto
      CUDA y cuánto es hacer $1/K$ del trabajo de DataLoader?
- [ ] **P4** Con $n=3$ y sin desvíos publicados, ¿en qué sentido E04 "ordena" a
      dos estrategias separadas por 2 segundos?
- [ ] **P5** La fila Ray de la Tabla 5.2, ¿es un planificador fijo o el mejor de
      cuatro?
- [ ] **P6** ¿Qué `mode` de `torch.compile` se usó? Si no es
      `reduce-overhead`, ¿de dónde sale la captura de CUDA Graphs de §4.5?
- [ ] **P7** La potencia relativa 1,00× en modelos grandes: ¿es un resultado o
      es el cap de 70 W de la T4?
- [ ] **P8** Las 12 de 12 celdas detectadas apuntan a peor calidad. ¿Por qué eso
      es "apartamiento sin signo"?
- [ ] **P9** HFTA hace fusión de modelos, compara contra MPS y tiene código
      público. ¿Por qué no está en el banco?
- [ ] **P10** El apéndice prueba separabilidad del gradiente. ¿Dónde está la
      prueba de que el paso del optimizador es separable, con `GradScaler`
      compartido?

---
---

# Arreglos de código en `fugue`

**Estos no se hacen de a uno.** Se juntan todos, se aplican en una tanda, se
regeneran figuras y tablas de una sola corrida, se copia el render **entero** a
`thesis/`, y recién ahí se bajan los textos que citan esos números.

El motivo es el de siempre y está en el `AGENTS.md` de `thesis`: el riesgo real
no es la copia, es **mezclar renders** — figuras de una corrida con números
citados de otra. Un render entero de una vez lo evita.

## La cascada: qué cifras del texto hay que rehacer después de regenerar

**Los números que aparecen abajo no son los definitivos.** Los calculé con mi
propio filtrado —sólo T4, sólo FIFO para Ray, sólo *features* completas del
Unificado— y `fugue` agrega de otra manera. Sirven para saber **en qué
dirección** se mueve cada cosa y para decidir si el arreglo conviene; **no para
escribirlos en el `.tex`**.

Regla: **primero el código, después regenerar, después leer las cifras nuevas
del render, y recién ahí escribir el texto.** Nunca al revés.

| Arreglo | Qué cifras del documento quedan sin validez |
| --- | --- |
| **F1** | La fila «Ray» de la Tabla 5.2 y todas las columnas HPO de las Tablas 5.6–5.8. Con ellas, los pasajes de §5.4 y §5.10 que las citan |
| **F3** | Nada de lo existente: **agrega** una columna y define los epígrafes. Pero habilita las afirmaciones de empate de `J06-2`, que necesitan la dispersión publicada para sostenerse |
| **F4** | Nada: **agrega** las potencias absolutas |
| **F5** | Seis cifras de §5.7, todas en `experiments.tex`: «**34** caen dentro de la banda» (`:1115`), «las **cinco** restantes» (`:1115`), la banda de **±0,77** de E01 (`:1117`), la de **±0,57** de E14 (`:1118`), «**30** de 39 … y **33** de 39 … contra **34** y **32**» (`:1157-1158`), y la banda de **±9,4** (`:1185`). Más la prosa que nombra **qué** experimentos quedan fuera, que puede cambiar de conjunto |

`F5` es la de cascada más larga: **seis cifras y un párrafo de interpretación**.
Por eso el borrador de §5.7 sólo reformula el título y el marco, y deja los
conteos explícitamente para después.

## El orden, y por qué importa

1. **Aplicar los `F<n>`** en `fugue`. Commit en `fugue` (inglés).
2. **Regenerar** figuras y tablas en una sola pasada. **No hace falta GPU**: sale
   de los CSV maestros. Ojo con `PYTHONPATH=src` si se corre desde un worktree,
   que si no el venv importa `main` y salen las figuras viejas.
3. **Copiar el render entero**: imágenes a `figs/` respetando subdirectorios,
   tablas a `paper/src/table_*.tex`.
4. **Rastrear la cascada**: todo número que la prosa cite de una tabla
   regenerada hay que volver a verificarlo. Los puntos afectados están marcados
   con ⛓️ abajo.
5. **Recién ahí**, los arreglos de texto que dependen de esos números.

Los puntos de texto que **no** citan números regenerados no esperan a nada de
esto y se pueden bajar antes.

## F1 — `_one_scheduler` / `_best_scheduler` seleccionan por tiempo

**Origen**: `J07-10`, `J06-4`. **Estado**: analizado, decidido arreglar el
código (decisión del autor, 2026-09-09).

### El defecto

`plotter.py:1738-1772` (`_best_scheduler`) y `summaries.py:175-187`
(`_one_scheduler`) eligen, por experimento, **el planificador con menor
$T_{group}$**, y después reportan la métrica que la figura o tabla pida.

Cuando la métrica reportada **es** el tiempo, es autoconsistente. Cuando es
energía, VRAM o utilización, **se selecciona por una variable y se reporta
otra**. Y como el más rápido en los cuatro HPO es siempre uno que poda, el
número reportado premia en parte a quien hizo menos trabajo.

Son **tres** problemas distintos que el mismo cambio arregla:

- **Correctitud** (`J07-10`): criterio de selección ≠ métrica reportada.
- **Divulgación** (`J06-4`): aun en las figuras de tiempo, es un máximo sobre
  cuatro y el epígrafe no lo dice.
- **Reproducibilidad** (`R6`): **6 de 8 elecciones son ruido** — en E14 sin
  compilar el margen es 0,5 s contra un desvío de 26,4, y en E13 el ganador se
  da vuelta según se compile. La selección no es estable, y un máximo sobre
  cuatro estimaciones ruidosas está sesgado hacia arriba (*winner's curse*).
  La fila «mejor» necesita esa salvedad además de las dos filas.

### El arreglo ya existe en el repo

`summaries.py:299-303`, la tabla integral, lleva **dos filas de Ray a propósito**:

```python
_INTEGRAL_ROWS = ("mp", "ray:fifo", "ray:best", "unified_model")
```

con el argumento correcto en el comentario: *"under FIFO it is the only row
comparable at equal work, and under its fastest scheduler it is the one a user
would actually run. Collapsing them would hide that the second number buys its
speed by doing less."*

**Aplicar ese mismo patrón** a las tablas resumen y a las figuras afectadas.

### Alcance verificado

| Artefacto | Vía | ¿Afectado? |
| --- | --- | --- |
| Tablas resumen 5.6–5.8 | `summaries.py:213` | **Sí** — energía, VRAM y utilización |
| Figuras `WORKLOAD` | `gen_comparison.py:490` (`one_scheduler=True`) | **Sí**, en las métricas que no son tiempo |
| Figuras `HPO` | `gen_comparison.py:458` (`one_scheduler=True`) | **Sí**, ídem |
| `tradeoffs.py:102` | `_best_scheduler` | **Sí** — energía contra VRAM |
| `plot_energy_vs_vram` | `plotter.py:2419` | **Sí** |
| `plot_scatter_util_vs_time` | `plotter.py:2504` | **Sí** |
| Figuras `BASE` | `one_scheduler=False` | No — ensamble/CV no tienen planificador |
| Tabla integral | `summaries.py:319` | No — ya lleva las dos filas |
| `_table_hpo` | conserva los cuatro | No |

### Riesgo a tener presente

Regenerar **cambia números que la prosa cita** en §5.4 y §5.10. Esa es la
cascada del paso 4. No se puede bajar el texto de esos puntos antes de tener el
render nuevo.

---

# Informes completos

Lo que sigue son los diez informes tal como los entregó cada jurado, sin editar.
Acá está la cita textual, la página y la corrección propuesta de cada punto del
checklist de arriba.


---

# J01 — informe completo

# Preliminares y Capítulo 1 (Introducción) — revisión

Tramo cubierto: pp. 1–13 del PDF (portada, Resumen, Agradecimientos, índice,
Capítulo 1 completo). Fuentes: `src/abstract.tex`, `src/introduction.tex`,
`src/motivation.tex`, `src/objective.tex`, `src/struture.tex`,
`src/acknowledgment.tex`, `main.tex`, `preamble.tex`.

## Veredicto

El capítulo está bien construido como pieza de argumentación: el problema se
plantea con evidencia externa, las tres contribuciones están enunciadas de forma
explícita y separable, y el hilo motivación → objetivo → estructura se sostiene.
Lo que lo frena es que varias afirmaciones del Resumen y de las contribuciones
son más fuertes que lo que el Capítulo 5 entrega —cobertura de hardware,
condición bajo la cual el Modelo Unificado gana, invariancia de la calidad— y
que el objetivo general está formulado como actividad ("comparar", "diseñar",
"implementar") sin criterio de cumplimiento: al final del documento no hay forma
de decir que no se cumplió. A eso se suma un problema material del documento
compilado: `src/publications.tex`, donde vive el único puntero al artefacto de
reproducibilidad, no está incluido en `main.tex`, y `src/acknowledgment.tex`
está vacío.

## Fortalezas

- La motivación no se apoya en sentido común sino en telemetría publicada
  (`introduction.tex:12-15,26-29`, Sencan et al. 2025, PEARC '25) y da cifras
  concretas —80 % de trabajos de un nodo, 78 % bajo una hora, 29 % de VRAM
  media—. Es más de lo que hace la mayoría de las tesinas de este tipo.
- La distinción de `motivation.tex:11-14` entre "completar más trabajo por hora
  de acelerador" y "elevar el porcentaje de tiempo en que la GPU figura como
  activa", con reenvío a §5.6, es una definición operativa del objetivo que
  después el Capítulo 5 efectivamente honra (`experiments.tex:906-940`). Es la
  mejor decisión argumental del capítulo.
- Las contribuciones (`introduction.tex:72-105`) están numeradas, son
  separables entre sí y la tercera declara explícitamente que reimplementa un
  trabajo ajeno. La honestidad de `abstract.tex:28-30` —Ray gana HPO "ejecuta
  menos trabajo, no lo ejecuta más rápido"— es exactamente lo que un jurado
  quiere leer en un resumen.
- Las citas del tramo sostienen lo que se les atribuye: verifiqué las nueve
  entradas usadas (`sencan2025gpuutil`, `deepensembles`, `asha`, `nvidia_mps`,
  `ray`, `raytune`, `hfta`, `unifiednn`, `mlperfpower`) contra `tesina.bib` y
  ninguna está forzada.
- Las cifras del Resumen que pude rastrear coinciden con las tablas: 5.8×
  ≈ `table_base_ensemble.tex` E06 MU sin compilar (5.78×), la "sexta parte de
  la energía" se sigue de 15.4k vs 2.51k m/J en ese mismo experimento, "los
  cuatro experimentos de HPO" es correcto (E12–E15, `table_hpo.tex`: Ray gana
  los cuatro sin compilación), y 1.47× / 33 % coincide con
  `experiments.tex:1584-1588`.

## Objeciones

### 1. El único objetivo específico falsable no se entrega — BLOQUEANTE

- **Gravedad**: bloqueante
- **Dónde**: p. 12, `src/objective.tex:22-27`
- **Cita**: «Desarrollar el *Modelo Unificado* a partir del enfoque descrito por
  UnifiedNN —cuyo código no fue publicado—, **reproducir de forma independiente
  los resultados reportados por sus autores sobre hardware equivalente**, […]»
- **El problema**: de los seis objetivos específicos, cinco son actividades que
  no pueden fracasar (diseñar, definir, implementar, proponer, interpretar). El
  único con valor de verdad es este, y el documento no lo cumple en el sentido
  que enuncia. El Capítulo 5 reproduce las **cargas** del trabajo original —los
  grupos A y B, aquí E16 y E17 (`experiments.tex:178-186`)— pero en ningún
  lugar contrasta las mediciones propias contra las cifras publicadas. Los
  números de UnifiedNN aparecen una sola vez en todo el documento, en
  `related.tex:196-197` («hasta un 81 % de reducción en tiempo […] y un 53 % de
  reducción en consumo de memoria»), y nunca vuelven: no hay tabla, figura ni
  párrafo que diga si esta implementación llegó al 81 %, al 40 % o al 10 %.
  Además, "hardware equivalente" se justifica por familia arquitectural y
  capacidad de VRAM (`experiments.tex:18-21`, `related.tex:236-238`), pero una
  L4 y una RTX 4090 difieren en un factor cercano a 3 en throughput FP32 y en
  torno a 6 en presupuesto de potencia: la equivalencia se afirma en las dos
  dimensiones que no gobiernan un speedup.
- **Qué haría falta**: o bien una tabla en §5.9 con las cifras reportadas por
  Taki et al. junto a las medidas aquí, con la salvedad de hardware
  cuantificada (TFLOPs y TDP de L4 vs RTX 4090), o bien reescribir el objetivo
  para que diga lo que el trabajo hace: "reproducir las cargas de referencia de
  UnifiedNN y evaluar sobre ellas una implementación independiente", sin
  prometer la reproducción de los resultados.

### 2. El documento compilado no dice dónde está el código ni los datos — BLOQUEANTE

- **Gravedad**: bloqueante
- **Dónde**: p. 2 y p. 11, `src/abstract.tex:5`, `src/objective.tex:1-3`,
  `main.tex` (todo el archivo)
- **Cita**: «Esta tesina estudia de manera sistemática y **reproducible** tres
  estrategias de ejecución concurrente sobre una única GPU»
  (`abstract.tex:5-6`); «comparar de forma sistemática, **reproducible** y
  sobre un mismo banco de pruebas» (`objective.tex:1-2`).
- **El problema**: la reproducibilidad es la propiedad que el título del aporte
  reclama dos veces, y el PDF entregado no contiene ningún puntero al
  artefacto. El archivo `src/publications.tex` existe (1206 bytes) y contiene
  la URL del repositorio, la mención de las 504 corridas y el código que genera
  figuras y tablas, pero **no está incluido en `main.tex`**: el `\input` no
  aparece ni en `main.tex` ni en `src/appendix.tex`. Un `grep` de `\url{` sobre
  todos los archivos efectivamente compilados devuelve cero resultados. Con lo
  que hay en el PDF, un lector con una T4 tiene versiones de software (§5.1)
  pero no tiene el banco, ni las definiciones de los 17 experimentos, ni los
  CSV. Lo mismo pasa con `src/acknowledgment.tex`, que tiene 0 bytes: la p. 4
  del PDF es un título de capítulo sobre una página en blanco.
- **Qué haría falta**: incluir `src/publications.tex` en `main.tex` (como
  sección de cierre o apéndice), y completar o eliminar el capítulo de
  Agradecimientos. Un jurado no debería recibir un PDF con un capítulo vacío.

### 3. El Resumen enuncia una condición de victoria que las propias tablas desmienten — MAYOR

- **Gravedad**: mayor
- **Dónde**: p. 2, `src/abstract.tex:30-34`
- **Cita**: «Para cargas homogéneas de modelos pequeños el Modelo Unificado es
  netamente superior, con hasta $5.8\times$ de aceleración y una sexta parte de
  la energía»
- **El problema**: la condición enunciada —homogénea + modelo pequeño— es
  insuficiente, y el contraejemplo está en el propio banco. E07
  (MobileNetV3-S, CIFAR-10, validación cruzada, $K=3$) es homogéneo y de clase
  pequeña, y ahí el Modelo Unificado rinde 1.32× contra 1.47× de MPS y 1.44× de
  Ray (`table_base_cv.tex`, filas E07): no es "netamente superior", pierde.
  Lo mismo en E14 (SimpleCNN, HPO, $K=8$): 1.12× contra 1.41× de MPS y 1.51× de
  Ray (`table_hpo.tex`). La condición correcta la da el propio Capítulo 5:
  hacen falta **suficientes sub-modelos por bucket** entre los cuales amortizar
  el costo fijo de `vmap` (`experiments.tex:1572-1580`: 1.58× con $K=15$,
  0.90× con $K=3$), y el Resumen la menciona recién más abajo, en la oración de
  la ablación, como si fuera un hallazgo distinto. Además, el 5.8× y la sexta
  parte de la energía provienen de **una sola celda** del banco (E06).
- **Qué haría falta**: reescribir la oración con la condición real —"cargas
  homogéneas con muchos sub-modelos de la misma arquitectura y modelos
  pequeños"— y decir de qué experimento sale el 5.8×.

### 4. El Resumen y la Introducción sobredimensionan la cobertura de hardware — MAYOR

- **Gravedad**: mayor
- **Dónde**: p. 2 y p. 9, `src/abstract.tex:16-17`, `src/introduction.tex:56-58`
- **Cita**: «ejecutados sobre GPUs NVIDIA de la familia Turing y Ada Lovelace en
  infraestructura de nube» (`abstract.tex:16-17`); «más dos cargas multi-modelo
  heterogéneas tomadas del trabajo de referencia, sobre GPU NVIDIA T4 y L4.
  Cuatro estrategias se comparan bajo condiciones estrictamente controladas»
  (`introduction.tex:56-59`)
- **El problema**: leído de corrido, el Resumen sugiere que el estudio abarca
  dos generaciones de GPU, que es exactamente la amenaza de validez que un
  jurado busca. No es así: **toda** la comparación entre estrategias vive en la
  T4 (`experiments.tex:243`: «Las cinco dimensiones cubren los mismos quince
  experimentos, E01--E15, todos sobre la T4»), y la L4 sostiene únicamente la
  ablación y E16/E17, que por construcción no participan de la comparación
  porque no tienen baseline secuencial equivalente
  (`experiments.tex:184-186`). La yuxtaposición del párrafo del banco con la
  frase "Cuatro estrategias se comparan" en `introduction.tex:56-59` induce a
  creer que las cuatro se comparan sobre los 17 experimentos y sobre las dos
  GPU; ninguna de las dos cosas es cierta.
- **Qué haría falta**: en el Resumen, "sobre una GPU NVIDIA T4 (Turing), con un
  estudio de ablación adicional sobre una L4 (Ada Lovelace)". En
  `introduction.tex:56-59`, separar la oración: los 15 experimentos comparables
  sobre T4; los 2 heterogéneos y la ablación sobre L4, sin baseline secuencial.

### 5. "Condiciones estrictamente controladas" contradice lo que §5.1 admite — MAYOR

- **Gravedad**: mayor
- **Dónde**: p. 9, `src/introduction.tex:59`, y p. 9,
  `src/introduction.tex:82-83`
- **Cita**: «Cuatro estrategias se comparan bajo **condiciones estrictamente
  controladas**» (`introduction.tex:59`); «evaluada contra un *baseline*
  secuencial sobre las mismas cargas, el mismo hardware y el mismo esquema de
  métricas» (`introduction.tex:82-83`)
- **El problema**: el Capítulo 5 dice lo contrario con todas las letras. MPS
  corre con el daemon activo y la GPU en modo *exclusive process*; Ray y el
  Modelo Unificado corren en modo *default* y sin MPS, y el propio texto
  concluye: «la comparación entre MPS y Ray no aísla el efecto del orquestador,
  sino que contrasta dos formas completas de compartir el dispositivo»
  (`experiments.tex:35-43`). Esa decisión es defendible —compara despliegues
  completos, no mecanismos— pero entonces la Introducción no puede vender
  control estricto sin nombrar el confounder. Como está, el lector llega a §5.1
  y descubre una salvedad que el capítulo de apertura le había negado.
- **Qué haría falta**: agregar en `introduction.tex:59` la aclaración de una
  línea que ya existe en §5.1 —cada estrategia se mide en el modo de cómputo
  con el que se despliega en la práctica— y remitir a §5.1.

### 6. La invariancia de la calidad se enuncia como verificada sin las tres salvedades que la acotan — MAYOR

- **Gravedad**: mayor
- **Dónde**: p. 9, `src/introduction.tex:85-88`
- **Cita**: «verifica además que **ninguna estrategia altere lo que el modelo
  aprende**, contrastando *accuracy* y pérdida contra el ruido propio del
  *baseline*»
- **El problema**: §5.7 es más cuidadosa que su resumen en la Introducción. (a)
  De las 39 comparaciones, **cinco caen fuera de la banda** en accuracy y siete
  en pérdida (`experiments.tex:1117-1124` y el párrafo siguiente); el texto las
  explica de forma razonable, pero "ninguna estrategia altera" no es lo que
  muestra la figura. (b) La verificación cubre **Ray sólo bajo FIFO**
  (`experiments.tex:1097-1103`), es decir que los tres planificadores con poda
  —los que ganan los cuatro experimentos de HPO y sostienen el titular del
  Resumen— quedan sin verificar; y sí tienen costo de calidad, medido en la
  Tabla de costo de poda (`experiments.tex:1240-1247`: entre 3 y 7 puntos
  porcentuales en E12 y E13). (c) Todo se mide sobre la rama **sin**
  `torch.compile` (`experiments.tex:1106-1110`), y el propio texto reconoce que
  con tres corridas la banda «funciona como referencia de magnitud y no como
  prueba de hipótesis».
- **Qué haría falta**: reformular como "verifica que la concurrencia no degrada
  de forma medible la calidad en las estrategias que entrenan todas las
  configuraciones hasta el final (34 de 39 celdas dentro del ruido del
  baseline), y cuantifica aparte lo que cuesta la poda". Es un resultado igual
  de vendible y es el que el capítulo sostiene.

### 7. Se le atribuye a UnifiedNN el mecanismo que es aporte propio de la tesina — MAYOR

- **Gravedad**: mayor
- **Dónde**: p. 9, `src/introduction.tex:39-42`
- **Cita**: «hasta esquemas que fusionan varios modelos dentro de un mismo
  contexto de ejecución —como HFTA o UnifiedNN— para **compartir el *kernel* de
  cómputo** entre entrenamientos concurrentes»
- **El problema**: es técnicamente incorrecto para UnifiedNN según la
  descripción que da la propia tesina. `related.tex:188-196` explica que, «a
  diferencia de HFTA, que fusiona matemáticamente los operadores de $N$ modelos
  idénticos en un único operador procesado en lote», UnifiedNN encapsula $N$
  modelos en un contenedor compartido «donde cada sub-modelo conserva su propio
  optimizador y función de pérdida pero comparte un único contexto CUDA». Y
  `method.tex:615-618` remata: UnifiedNN entrena «sin *streams* CUDA
  explícitos, por lo que los *kernels* caen en el *default stream* y se
  serializan». Es decir: UnifiedNN comparte contexto y allocator, no kernel. El
  kernel compartido lo introduce **esta tesina**, con `vmap`
  (`method.tex:620-635`). La frase, tal como está, regala a la literatura
  previa el mecanismo que después la ablación mide como aporte propio, y debilita
  la separabilidad de la contribución 3.
- **Qué haría falta**: distinguir las dos familias en la misma oración: HFTA
  fusiona operadores; UnifiedNN comparte contexto CUDA y allocator sin fusionar
  kernels. Cuesta media línea y refuerza la contribución.

### 8. La evidencia empírica de la motivación es sobre nodos HPC, no sobre dispositivos ni sobre cargas de ML — MAYOR

- **Gravedad**: mayor
- **Dónde**: p. 8, `src/introduction.tex:11-15` y `:26-29`
- **Cita**: «muchos entrenamientos pequeños o medianos, independientes entre sí,
  **sobre un único dispositivo**. Un relevamiento de 2025 sobre la telemetría
  del supercomputador Perlmutter (NERSC) […] muestra que el 80 % de los trabajos
  que usan GPU solicita **un único nodo** y que el 78 % se completa en menos de
  una hora»
- **El problema**: hay dos saltos. El primero es de unidad: un nodo GPU de
  Perlmutter lleva cuatro A100, de modo que "solicita un único nodo" no es
  evidencia de "sobre un único dispositivo" —es compatible con trabajos que
  usan las cuatro GPU—. El segundo es de población: Perlmutter es un
  supercomputador de cómputo científico, y el relevamiento no dice que esos
  trabajos sean ensambles, validación cruzada o HPO, que es la premisa que el
  párrafo necesita. A eso se suma un problema de transferencia con la propia
  evaluación: el 29 % de VRAM media se mide sobre A100 de 40/80 GB, mientras
  todos los experimentos comparables de esta tesina corren en una T4 de 16 GB,
  donde el mismo modelo ocupa una fracción muy distinta del dispositivo. La
  cita es buena y es correcta; lo que no cierra es la inferencia que se le
  cuelga.
- **Qué haría falta**: (a) decir "un único nodo" y explicitar que el trabajo
  asume, no demuestra, el paso a un único dispositivo; (b) agregar una
  referencia sobre la composición de cargas de experimentación en ML —o
  reconocer que el argumento de "omnipresencia" de ensambles/CV/HPO
  (`motivation.tex:16-19`) es apelación a la práctica, no evidencia—; (c)
  advertir que el margen de subutilización medido sobre A100 no traslada
  linealmente a una T4.

### 9. El objetivo general no admite verificación — MAYOR

- **Gravedad**: mayor
- **Dónde**: p. 11, `src/objective.tex:1-8`
- **Cita**: «El objetivo general de esta tesina es **comparar de forma
  sistemática, reproducible y sobre un mismo banco de pruebas** distintas
  estrategias de concurrencia […], evaluando su impacto en el rendimiento, la
  utilización del acelerador y el consumo energético»
- **El problema**: es un objetivo de actividad, no de resultado. No hay
  preguntas de investigación, no hay hipótesis y no hay criterio de
  cumplimiento: cualquier resultado, incluido "las tres estrategias son
  indistinguibles del baseline", satisfaría el enunciado. Los seis objetivos
  específicos comparten el defecto —cinco empiezan en "diseñar", "definir",
  "implementar", "proponer", "interpretar"— y el único falsable es el que la
  objeción 1 muestra que no se entrega. La consecuencia práctica se ve en el
  Capítulo 6: las "contribuciones alcanzadas" (`conclusions.tex:70-93`) se
  autoevalúan una a una, pero como ninguna podía fallar, la evaluación no
  informa. El material para hacerlo verificable ya está escrito: §5.11 es una
  guía de selección por régimen, y §5.8 formula un resultado con estructura de
  hipótesis contrastable (¿depende la tasa de amortización de la estrategia?).
- **Qué haría falta**: agregar dos o tres preguntas de investigación
  explícitas —del tipo "¿existe una estrategia dominante en tiempo y energía a
  la vez?", "¿el orden por tiempo coincide con el orden por energía?", "¿altera
  la concurrencia la calidad del entrenamiento por encima del ruido del
  baseline?"— y decir con qué evidencia se responderían. Las tres se responden
  en el Capítulo 5; sólo falta declararlas al frente.

### 10. La Introducción dice "17 experimentos" donde la comparación cubre 15 — MAYOR

- **Gravedad**: mayor (por reincidencia; el Capítulo 6 lo repite)
- **Dónde**: p. 9, `src/introduction.tex:54-59`
- **Cita**: «Para ello se diseñó un banco de 17 experimentos que cubre los tres
  tipos de carga más comunes […] Cuatro estrategias se comparan bajo
  condiciones estrictamente controladas»
- **El problema**: E16 y E17 «no participan de la comparación entre estrategias
  —no hay un *baseline* secuencial equivalente para ellos— sino únicamente del
  estudio de ablación» (`experiments.tex:184-187`). El banco comparativo es de
  15, y las cinco dimensiones de resultados cubren exactamente esos 15
  (`experiments.tex:243`). El número 17 vuelve a aparecer sin la salvedad en
  `conclusions.tex:12` y `conclusions.tex:72`, de modo que el lector que sólo
  lea apertura y cierre se lleva el número inflado.
- **Qué haría falta**: "un banco de 17 experimentos, 15 de los cuales admiten
  comparación de estrategias contra un baseline secuencial y 2 —las cargas
  heterogéneas del trabajo de referencia— sirven al estudio de ablación".

### 11. El "factor de cinco" del punto de equilibrio no vale contra el secuencial — MENOR

- **Gravedad**: menor
- **Dónde**: p. 9–10, `src/introduction.tex:92-95`
- **Cita**: «ese punto separa al Modelo Unificado del resto **por un factor de
  cinco**»
- **El problema**: los puntos de equilibrio medidos son 268 s para el Modelo
  Unificado contra 1008 s (secuencial), 1322 s (Ray) y 1325 s (MPS)
  (`experiments.tex:1299-1301`). El factor es 4.9 contra MPS y Ray, pero 3.8
  contra el secuencial, que también es parte de "el resto". Redondear 4.9 a
  cinco es admisible; extenderlo al secuencial no.
- **Qué haría falta**: «lo separa de las otras dos estrategias concurrentes por
  casi cinco, y del baseline secuencial por casi cuatro».

### 12. Novedad reclamada sobre un hecho conocido — MENOR

- **Gravedad**: menor
- **Dónde**: p. 9, `src/introduction.tex:89-92`
- **Cita**: «lo que revela **un efecto que ningún trabajo previo estudia**: la
  compilación es un costo fijo que se amortiza con la duración del
  entrenamiento»
- **El problema**: que el *warm-up* de `torch.compile` es un costo fijo que se
  amortiza con la duración de la corrida está documentado por PyTorch y es de
  conocimiento común entre quienes lo usan; no es un hallazgo. Lo genuinamente
  nuevo —y lo que el propio Capítulo 2 reclama con precisión
  (`related.tex:201-213`: «ningún trabajo previo estudia cómo `torch.compile`
  interactúa con estrategias de concurrencia»)— es la interacción con la
  estrategia de compartición y la medición del desplazamiento del punto de
  equilibrio. Como está redactada, la frase le regala al jurado una objeción
  fácil sobre una contribución que sí es defendible.
- **Qué haría falta**: adoptar en la Introducción la formulación de
  `related.tex:201-213`, que ya es correcta.

### 13. El Resumen generaliza el resultado de los *streams* desde un solo experimento — MENOR

- **Gravedad**: menor
- **Dónde**: p. 2, `src/abstract.tex:37-39`
- **Cita**: «los *streams* CUDA aportan **únicamente en cargas heterogéneas que
  ocupan la GPU sin llenarla** ($1.47\times$ y un 33 % menos de energía)»
- **El problema**: la condición se enuncia como ley y proviene de una única
  celda: los *streams* rinden en E17 y en ninguno de los otros cinco
  experimentos de la ablación, incluido E16, que también es heterogéneo
  (`experiments.tex:1583-1590`). La ablación corre con $n=2$
  (`experiments.tex:50-56`), y §5.9 admite que no hay traza de kernels que
  muestre solapamiento: «Lo medido acá es tiempo extremo a extremo, no ocupación
  simultánea de los SMs» (`experiments.tex:1614-1617`). Es decir, la condición
  "ocupa la GPU sin llenarla" es una explicación post hoc del contraste
  E16/E17, no un factor manipulado.
- **Qué haría falta**: en el Resumen, "aportan en una de las dos cargas
  heterogéneas evaluadas, la que ocupa la GPU sin llenarla".

### 14. Precisión de las cifras de MPS en el Resumen — MENOR

- **Gravedad**: menor
- **Dónde**: p. 2, `src/abstract.tex:25-28`
- **Cita**: «MPS es la más robusta, con aceleraciones de hasta $2.5\times$
  respecto del secuencial en cargas de modelos pequeños y hasta $2.1\times$ en
  medianos y grandes, mientras que Ray gana los cuatro experimentos de HPO **sin
  compilación**»
- **El problema**: dos cosas. Primera, el 2.1× de medianos/grandes sólo existe
  en la rama **con** compilación (E11, MPS compilado: 2.14×; sin compilar el
  máximo de la clase es 1.79×, `table_base_cv.tex`), mientras la misma oración
  cualifica a Ray como "sin compilación": el lector aplica el mismo régimen a
  ambos y no corresponde. Segunda, el Resumen sólo reporta máximos. Las medias
  geométricas del banco —el número que describe el comportamiento típico— son
  1.64 sin compilar y 1.26 compilando para MPS
  (`table_summary_speedup.tex`), y no aparecen. Tampoco aparece que compilar
  *encarece* el tiempo un 24.9 % en MPS y un 21.6 % en Ray
  (`experiments.tex:1268-1271`), que es uno de los tres hallazgos que la
  Introducción declara contribución.
- **Qué haría falta**: dar la media geométrica junto al máximo y aclarar el
  régimen de compilación de cada cifra; y una oración sobre el resultado de
  `torch.compile`, hoy ausente del Resumen pese a ser contribución declarada.

### 15. La estructura anunciada no coincide del todo con la real — MENOR

- **Gravedad**: menor
- **Dónde**: pp. 12–13, `src/struture.tex:11-28`
- **Cita**: «introduce los fundamentos […]: el modelo de ejecución de las GPU y
  CUDA, la tecnología MPS, el entrenamiento de redes neuronales, los tipos de
  carga de trabajo, la arquitectura de Ray, los planificadores de HPO, la carga
  de datos en PyTorch, `torch.compile`, la fusión de modelos […]»
- **El problema**: el orden anunciado no es el del Capítulo 3 (índice, p. 5:
  3.1 GPU/CUDA, 3.2 entrenamiento, 3.3 DataLoader, 3.4 compilación, 3.5 cargas,
  3.6 HPO, 3.7 MPS, 3.8 Ray, 3.9 fusión, 3.10 energía). MPS pasa del segundo
  lugar anunciado al séptimo real. Más importante: la descripción del Capítulo 5
  (`struture.tex:24-28`) omite §5.7 (invariancia de la calidad) y §5.8
  (`torch.compile`) —dos de los tres resultados que la Introducción eleva a
  contribución— y también §5.11 (guía de selección por régimen), que es el
  entregable práctico del trabajo.
- **Qué haría falta**: reordenar la enumeración de Preliminares para que siga al
  capítulo, y agregar a la descripción del Capítulo 5 la invariancia de la
  calidad, el estudio de `torch.compile` y la guía de selección.

### 16. Defectos formales de los preliminares — MENOR

- **Gravedad**: menor
- **Dónde**: pp. 1, 4, 5–6; `preamble.tex:155-209`, `main.tex:19-32`,
  `src/acknowledgment.tex`
- **El problema**: (a) la portada no lleva fecha ni lugar, y el autor y el
  director figuran sin tildes («Arroyo, Joaquin», «Dr. Gerard, Matias»,
  `preamble.tex:194,199`); (b) el capítulo Agradecimientos está vacío (p. 4);
  (c) el documento tiene 33 figuras y 13 tablas y no incluye ni índice de
  figuras ni índice de tablas —no hay `\listoffigures` ni `\listoftables` en
  `main.tex`—, lo que obliga a buscar cada figura por hojeo; (d) ni el Resumen
  ni los Agradecimientos aparecen en el Índice general, porque son `\chapter*`
  sin entrada de TOC (`main.tex:20,24`); (e) la numeración es arábiga desde la
  portada, sin romanos para el material preliminar; (f) no hay resumen en
  inglés ni *keywords* en inglés, que la mayoría de los reglamentos pide para
  indexación —conviene verificar la norma de FCEIA antes de decidir.
- **Qué haría falta**: agregar `\listoffigures` y `\listoftables` después del
  índice, `\addcontentsline` para Resumen y Agradecimientos, fecha en la
  portada, corregir las tildes y resolver el capítulo vacío.

### 17. El título promete más de lo que el trabajo desarrolla — MENOR

- **Gravedad**: menor
- **Dónde**: p. 1, `preamble.tex:177-178`
- **Cita**: «Desarrollo de estrategias para el entrenamiento **paralelo** de
  modelos neuronales en GPUs individuales»
- **El problema**: dos desajustes. El plural "estrategias desarrolladas": de las
  cuatro evaluadas, dos son tecnologías de terceros usadas tal cual (MPS, Ray),
  una es el baseline y sólo el Modelo Unificado se implementa —y es la
  reimplementación de un enfoque publicado, no un diseño propio, cosa que la
  contribución 3 declara con honestidad (`introduction.tex:97-99`)—. Y
  "paralelo" contra "concurrente": todo el documento argumenta en términos de
  concurrencia y compartición de un dispositivo, y `abstract.tex`,
  `objective.tex` y el Capítulo 4 usan sistemáticamente "concurrente". El
  título es la única aparición de "paralelo".
- **Qué haría falta**: no es exigible cambiar el título a esta altura, pero sí
  conviene que la Introducción diga en una línea por qué el trabajo llama
  concurrencia a lo que el título llama paralelismo, para que el jurado no lo
  lea como imprecisión.

### 18. Cita duplicada en la misma oración — MENOR

- **Gravedad**: menor
- **Dónde**: p. 10, `src/motivation.tex:25-28`
- **Cita**: «MPS~\cite{nvidia_mps} habilita ejecución concurrente real de
  *kernels* entre procesos al compartir un único conjunto de recursos de
  *scheduling* entre todos sus clientes~\cite{nvidia_mps}»
- **El problema**: la misma referencia aparece dos veces en una oración de dos
  renglones. Es cosmético, pero en una página con cinco citas llama la
  atención.
- **Qué haría falta**: dejar una sola.

## Preguntas de defensa

1. El objetivo específico de `objective.tex:24-25` dice "reproducir de forma
   independiente los resultados reportados por sus autores". ¿Dónde, en el
   documento, puedo comparar sus mediciones con el 81 % de reducción de tiempo
   y el 53 % de memoria que UnifiedNN reporta? Si esa comparación no está,
   ¿considera cumplido el objetivo, y con qué criterio?

2. Sostiene que una L4 es "hardware equivalente" a la RTX 4090 del trabajo
   original. La equivalencia se argumenta por familia arquitectural y VRAM,
   pero difieren en torno a 3× en throughput FP32 y 6× en TDP. ¿Por qué esas
   dos dimensiones no afectan a un resultado que es, precisamente, un cociente
   de tiempos?

3. El Resumen afirma que "para cargas homogéneas de modelos pequeños el Modelo
   Unificado es netamente superior". En E07 —MobileNetV3-S, validación cruzada,
   $K=3$, homogéneo y pequeño— el Modelo Unificado da 1.32× y pierde contra MPS
   (1.47×) y Ray (1.44×). ¿Cuál es entonces la condición que separa E06 de E07,
   y por qué no es esa la que figura en el Resumen?

4. La contribución 2 afirma que el trabajo "verifica que ninguna estrategia
   altera lo que el modelo aprende". Esa verificación excluye los tres
   planificadores con poda de Ray, que son los que ganan los cuatro
   experimentos de HPO, y la §5.7 misma mide entre 3 y 7 puntos porcentuales de
   costo de calidad en E12 y E13. ¿Sobre qué población vale la afirmación, y
   qué diría un usuario que adopta Ray con ASHA guiándose por su Resumen?

5. La Introducción vende "condiciones estrictamente controladas", pero §5.1
   admite que MPS corre en modo *exclusive process* y Ray y el Modelo Unificado
   en *default*. ¿Cuánto de la ventaja de MPS sobre Ray es atribuible al
   mecanismo y cuánto al modo de cómputo del dispositivo? ¿Qué experimento
   permitiría separarlos?

6. La evidencia que motiva todo el trabajo —el relevamiento de Perlmutter— es
   sobre nodos de un supercomputador HPC de cuatro A100 cada uno, y sus
   experimentos corren en una T4 de 16 GB. ¿Qué le hace pensar que el 29 % de
   utilización media de VRAM medido allí describe el régimen que usted evalúa
   acá?

7. `src/publications.tex`, con la URL del repositorio y la mención de las 504
   corridas, no está incluido en `main.tex`. ¿Cómo espera que alguien reproduzca
   un trabajo cuyo aporte declarado es la reproducibilidad, con lo que hay en el
   PDF entregado?

---

# J02 — informe completo

# Capítulo 2 — Trabajos Relacionados (pp. 14–19) — revisión

## Veredicto

El capítulo está bien organizado y, a diferencia de la mayoría de los estados
del arte de tesina, sí posiciona la contribución: en cada sección dice qué
queda fuera del trabajo citado y por qué eso deja lugar a esta tesina. Lo que
lo frena es la fidelidad de las citas: verifiqué las siete fuentes centrales
contra los papers originales y cuatro de ellas están mal citadas en números o
en baseline (Salus, HFTA, MISO, UnifiedNN), dos entradas del `.bib` identifican
mal el trabajo (Zico tiene autores, título y venue equivocados; Salus tiene el
título equivocado), y §2.3 descarta a HFTA con un argumento que es exactamente
el régimen que la tesina reclama como su aporte. A eso se suman tres
contradicciones internas con los Capítulos 3, 4 y 5 que un jurado va a
encontrar de inmediato. Ninguna es irreparable, pero la 1 y la 2 hay que
resolverlas antes de defender.

---

## Fortalezas

- **El eje organizador es el correcto.** Ordenar por nivel de la pila
  (*driver* → planificación → *framework* → energía) hace legible un espacio
  poblado y le da al lector una grilla para ubicar la contribución propia. Es
  la elección natural para un problema que se puede atacar desde cuatro capas.

- **Robroek et al. está citado con precisión quirúrgica.** Contrasté
  `src/related.tex:57–73` contra el resumen del paper (arXiv 2209.06018): el
  "cuadruplicar el *throughput* agregado aun cuando el tiempo por época
  empeora", la condición de que "la suma de las huellas de memoria y de las
  necesidades de cómputo entre en el dispositivo", la rigidez de MIG bajo carga
  heterogénea y la recomendación de MPS "para un único usuario que envía
  trabajos de entrenamiento" están **literalmente** en el paper. Es el ancla
  correcta para justificar la elección de MPS y el capítulo la usa bien.

- **Gilman y Walls está bien usado.** La afirmación de `related.tex:18–23`
  ("un costo que la caracterización de Gilman y Walls describe como lo bastante
  alto para que el propio *driver* evite realizar conmutaciones completas") se
  corresponde con su observación textual: *"our observations suggest that
  resources such as shared memory and registers are not transferred on and off
  the SM between time slices, potentially to reduce the overhead of
  context-switching"*. Es una paráfrasis honesta de un hallazgo real, no un
  adorno.

- **El párrafo de PipeSwitch es un modelo de honestidad comparativa.**
  `related.tex:136–141` aclara por iniciativa propia que los 3 ms *no* son
  comparables con la conmutación de contexto CUDA que evita MPS, y por qué. Ese
  cuidado es exactamente el que falta en los párrafos de Salus y HFTA.

- **El párrafo "desde adentro / desde afuera"** (`related.tex:143–156`, p. 17)
  es la mejor página del capítulo: identifica una diferencia arquitectural real
  y la convierte en tres capacidades concretas. Solo hay que corregirle una
  cláusula falsa (objeción 7) y quitarle la conclusión no verificable
  (objeción 15).

- **Señalar que ninguno de los sistemas de §2.2 reporta energía es el hueco
  correcto.** El problema no es el señalamiento sino cómo se lo enuncia
  (objeción 10).

---

## Objeciones

### 1. HFTA es el competidor directo del escenario que la tesina reclama como aporte, y se lo descarta con un argumento que se contradice once líneas después

- **Gravedad**: bloqueante
- **Dónde**: p. 17, `src/related.tex:181–186` (y su contradicción en p. 18,
  `src/related.tex:224–229`)
- **Cita**: *"La limitación principal del enfoque es su restricción a
  workloads homogéneos: los $N$ modelos deben tener exactamente el mismo tipo y
  dimensiones de operadores, lo que excluye escenarios de validación cruzada
  con distintas arquitecturas o HPO que modifique la topología de la red."*
  Y once líneas después: *"deja sin explorar los ensambles y la validación
  cruzada, igualmente comunes en la práctica y donde la fusión tiene mucho más
  margen porque los sub-modelos comparten arquitectura. Esa brecha es la que
  motiva la extensión evaluada en esta tesina."*
- **El problema**: son dos usos incompatibles de la misma propiedad. La
  validación cruzada es el caso homogéneo por antonomasia —todos los *folds*
  comparten arquitectura, es el propio capítulo el que lo dice en la segunda
  cita—, de modo que la restricción a *workloads* homogéneos **no** excluye la
  validación cruzada: la incluye. El capítulo descarta a HFTA por homogéneo y
  acto seguido funda su propia contribución en la homogeneidad.
  Y hay algo más grave. Verifiqué el texto de HFTA (ar5iv 2102.02344, §1): en
  GPU, HFTA reporta *"2.42× to 11.50× higher training throughput than running
  the training jobs without sharing […], **1.25× to 4.72× than MPS** and 1.33×
  to 4.88× than MIG"*, y *"HFTA can also fit 1.50× to 9.43× more training jobs
  on the same GPU than MPS"*. Es decir: HFTA ya hizo la comparación
  fusión-vs-MPS que esta tesina presenta como su hueco, sobre cargas
  homogéneas, con código público (a diferencia de UnifiedNN), y además la
  integró en algoritmos de *tuning* (HFHT). HFTA es el *baseline* obvio de
  E01–E15 y no aparece en la evaluación.
- **Qué haría falta**: (a) reescribir el párrafo para reconocer que HFTA cubre
  exactamente el régimen homogéneo (ensamble, CV, HPO sin cambio de topología)
  y que ya se compara contra MPS y MIG; (b) o bien medir el Modelo Unificado
  contra HFTA en E01–E15, o bien dar una justificación explícita y defendible
  de por qué no —y "requiere adaptar el código del modelo" no alcanza cuando la
  alternativa elegida fue reimplementar desde cero un sistema sin código
  publicado. La diferencia real que §4.5 sí identifica (`method.tex:471–481`:
  `vmap` sobre `nn.Module` sin modificar vs. biblioteca de capas fusionadas, y
  *buckets* parcialmente homogéneos vs. todo-o-nada) es un argumento de
  ingeniería legítimo, pero pertenece al Capítulo 2 y no reemplaza a una
  medición.

---

### 2. Las cifras atribuidas a Salus no existen en el paper

- **Gravedad**: bloqueante
- **Dónde**: p. 15, `src/related.tex:93–95`
- **Cita**: *"En workloads mixtos, Salus reporta mejoras de entre $2\times$ y
  $7\times$ en tiempo de completitud de jobs y una utilización de GPU sostenida
  por encima del 80\,\% frente al 30\,\% de la ejecución exclusiva."*
- **El problema**: el resumen de Salus dice, textualmente: *"Salus can improve
  the average completion time of DL training jobs by **3.19×**, GPU utilization
  for hyper-parameter tuning by **2.38×**, and GPU utilization of DL inference
  applications by **42×** over not sharing the GPU and **7×** over NVIDIA MPS"*.
  El rango "2× a 7×" fabrica un intervalo tomando los extremos de **tres
  métricas distintas**: 2.38× es utilización en HPO, 7× es utilización en
  *inferencia* frente a MPS, y el único número de tiempo de completitud es
  3.19×, que no aparece. Los valores 80\,\% y 30\,\% no figuran en el paper
  (busqué "80%" y "30%" en el texto completo: cero apariciones). Es la
  atribución más grave del capítulo porque el número mal citado sostiene la
  conclusión de la objeción 15 ("los *speedups* de Salus o Zico superan
  frecuentemente los de las estrategias evaluadas aquí").
- **Qué haría falta**: reemplazar por "3.19× en tiempo medio de completitud de
  *jobs* de entrenamiento y 2.38× en utilización de GPU en ajuste de
  hiperparámetros". Si se quiere conservar un dato de utilización sostenida,
  citar figura y sección exactas. Agregar además que Salus está integrado con
  **TensorFlow**, no con PyTorch: eso refuerza el argumento de
  incomparabilidad que el propio capítulo quiere hacer.

---

### 3. Dos entradas del `.bib` identifican mal el trabajo citado

- **Gravedad**: bloqueante
- **Dónde**: `paper/tesina.bib:105–110` (Salus) y `paper/tesina.bib:112–119`
  (Zico); se propaga a las etiquetas impresas [YC20] (p. 15) y [KJKP21] (p. 16)
- **Cita**: `title = {Salus: Fine-Grained {GPU} Sharing Among {CNN}
  Applications}` y `author = {Kim, Gangmuk and Jeong, Jeongseob and Kim, Jinkyu
  and Park, Myeongjae}, title = {Zico: Toward {GPU} Utilization Efficiency for
  {DNN} Training}, booktitle = {18th USENIX Symposium on Networked Systems
  Design and Implementation (NSDI)}`
- **El problema**:
  - **Salus**: el título real es *"Salus: Fine-Grained GPU Sharing **Primitives
    for Deep Learning** Applications"* (arXiv 1902.04610, MLSys'20). El título
    inventado además restringe el trabajo a CNN, lo que es falso y refuerza la
    lectura errónea del capítulo.
  - **Zico**: los tres campos están mal. Autores reales: Gangmuk **Lim**,
    Jeongseob **Ahn**, Wencong **Xiao**, Youngjin **Kwon**, Myeongjae **Jeon**
    (el `.bib` conserva los nombres de pila y sustituye todos los apellidos).
    Título real: *"Zico: **Efficient GPU Memory Sharing for Concurrent** DNN
    Training"*. Venue real: **USENIX ATC 2021**, no NSDI.
    Un jurado que quiera leer la fuente no la va a encontrar.
  - Menores del mismo tipo: `gilman2021concurrency` (`:284–293`) es `@misc`
    arXiv, pero el trabajo apareció en el 39.º *International Symposium on
    Computer Performance, Modeling, Measurements and Evaluation* (Performance
    '21). `mlperfpower` (`:211–219`) es `@misc` arXiv, pero se publicó en
    **HPCA 2025**, DOI 10.1109/HPCA61900.2025.00092, pp. 1201–1216.
- **Qué haría falta**: corregir las dos entradas y retipar las dos `@misc` a
  `@inproceedings`. Con `unifiednn` el `@misc` sí es correcto (sigue siendo
  preprint).

---

### 4. "Esta tesina evalúa exclusivamente mecanismos disponibles en producción" es falso para la propia contribución

- **Gravedad**: mayor
- **Dónde**: p. 16, `src/related.tex:114–118`
- **Cita**: *"A diferencia de Salus y Zico ---que requieren un runtime
  intermediario especializado---, esta tesina evalúa exclusivamente mecanismos
  disponibles en producción (MPS, Ray Tune) sin modificar el stack CUDA ni el
  framework PyTorch. Esta restricción de diseño hace que los resultados sean
  directamente aplicables por cualquier equipo sin infraestructura adicional."*
- **El problema**: la tesina evalúa **cuatro** estrategias, y la cuarta —el
  Modelo Unificado, que es la contribución— no es un mecanismo disponible en
  producción. Es una reimplementación desde cero de un sistema cuyo código no
  fue publicado, que exige apilar parámetros, `vmap` + `functional_call`, un
  esquema de *buckets*, pérdida fusionada y, en la rama *compile*, captura
  manual de un CUDA Graph sobre un *stream* fijo (`method.tex:458–1000`). La
  frase enumera solo MPS y Ray, justo donde fija la ventaja arquitectural del
  trabajo, y omite la estrategia que le da sentido a la tesina. La segunda
  oración es directamente insostenible para el Modelo Unificado: no es
  "directamente aplicable por cualquier equipo sin infraestructura adicional",
  requiere la biblioteca `chorus`.
- **Qué haría falta**: separar las dos afirmaciones. MPS y Ray sí son
  mecanismos de producción; el Modelo Unificado es código de aplicación
  (no modifica CUDA ni PyTorch, pero sí exige integración). La distinción
  correcta frente a Salus/Zico no es "producción vs. investigación" sino
  "capa de aplicación vs. *runtime* sustituido".

---

### 5. El puente que se tiende desde Zico al Modelo Unificado invierte el mecanismo de Zico

- **Gravedad**: mayor
- **Dónde**: p. 16, `src/related.tex:110–112`
- **Cita**: *"La observación de Zico es igualmente aplicable entre los
  sub-modelos de un contexto unificado, donde un único asignador de memoria
  conoce la fase en la que se encuentra cada uno."*
- **El problema**: lo que Zico explota no es *conocer* la fase sino que las
  fases de los *jobs* concurrentes estén **desfasadas**: el sistema busca el
  momento óptimo para arrancar el *forward* de un *job* mientras corre el
  *backward* de otro, de modo que los picos de memoria no coincidan y el
  *footprint* agregado baje. En el Modelo Unificado los $K$ sub-modelos avanzan
  en *lockstep*: `vmap` despacha los $K$ *forward* en un único *kernel* batched
  (`method.tex:620–640`), o sea que las fases están **sincronizadas** por
  construcción y los picos de activaciones coinciden exactamente. La condición
  que Zico necesita desaparece precisamente por efecto de la fusión. Saber la
  fase de cada sub-modelo no sirve de nada si todas las fases son la misma.
- **Qué haría falta**: o bien retirar la transferencia, o bien argumentar el
  caso opuesto —que la fusión obtiene su ahorro de memoria por una vía distinta
  (contexto CUDA y *buffers* residentes una sola vez, `method.tex:503–507`) y
  que renuncia deliberadamente al desfasaje que explota Zico. Ese sería un
  párrafo honesto y además más interesante.

---

### 6. El puente desde Salus confunde información con mecanismo

- **Gravedad**: mayor
- **Dónde**: pp. 15–16, `src/related.tex:96–101`
- **Cita**: *"Ambas primitivas requieren un runtime intermediario […]
  precisamente porque los procesos no se observan entre sí; dentro de un único
  contexto compartido, como el del Modelo Unificado, la información que Salus
  debe reconstruir está disponible de forma directa."*
- **El problema**: lo que Salus aporta no es información sino un **mecanismo**
  de preempción a granularidad de iteración (*fast job switching*). Tener la
  información no otorga la capacidad de preemptar. De hecho la rama *compile*
  del Modelo Unificado es explícitamente **no** preemptiva: el grupo no puede
  encogerse sin invalidar el CUDA Graph (`experiments.tex:1560`,
  `method.tex:610–614`). El párrafo insinúa una superioridad que el diseño
  propio no tiene, y lo hace en el punto exacto donde el lector espera la
  delimitación honesta.
- **Qué haría falta**: decir que el contexto unificado hace innecesaria la
  *memory sharing* de Salus (el asignador es uno solo) pero **no** aporta el
  *fast job switching*, y que la rama *compile* renuncia a la preempción por
  diseño.

---

### 7. "MPS y Ray no pueden interrumpir un job en curso" contradice al Capítulo 3 y a la propia carga de HPO

- **Gravedad**: mayor
- **Dónde**: p. 17, `src/related.tex:152–156`
- **Cita**: *"MPS y Ray, en cambio, operan desde afuera: no ven las reservas de
  memoria del framework, no pueden interrumpir un job en curso ni conocen la
  estructura interna del modelo"*
- **El problema**: interrumpir *trials* en curso es la razón de ser de los
  planificadores de Ray Tune, y la tesina los usa. §3.6 lo describe:
  ASHA promueve o elimina en cada *rung* y *"Los eliminados liberan sus
  recursos"* (`prev_concepts.tex:292`); *Median Stopping* *"se detiene en el
  paso $t$"* (`prev_concepts.tex:297–303`). El matiz correcto es la
  **granularidad**: Salus preempta en el límite de una iteración, Ray Tune corta
  en un *checkpoint* de época. Ese es un argumento válido; la frase tal como
  está es falsa.
- **Qué haría falta**: reformular a "no pueden preemptar en el límite de una
  iteración —la granularidad de Ray Tune es el *checkpoint* de época—", y notar
  que MPS efectivamente no ofrece ninguna preempción ni prioridades (lo cual,
  además, está respaldado por la fuente que ya citan: Gilman y Walls, *"it is
  not possible to assign a scheduling priority to a task"*).

---

### 8. La "equivalencia" L4 ≈ RTX 4090 y la comparación prometida contradicen al Capítulo 5

- **Gravedad**: mayor
- **Dónde**: p. 18, `src/related.tex:234–240`
- **Cita**: *"lo evalúa sobre hardware de nube equivalente al del trabajo
  original: una GPU NVIDIA L4, que comparte la arquitectura Ada Lovelace y la
  capacidad de VRAM con la RTX~4090 allí utilizada. La comparación se hace
  directamente contra MPS y Ray bajo las mismas cargas de trabajo,
  extendiéndola a workloads homogéneos además de las dos configuraciones
  heterogéneas descritas por sus autores."*
- **El problema**: son dos afirmaciones y ninguna se sostiene como está.
  (a) "Equivalente" vale solo para dos ejes (arquitectura y capacidad de VRAM)
  y falla en los tres que importan: L4 ≈ 30 TFLOPS FP32, 300 GB/s, **72 W** de
  TDP; RTX 4090 ≈ 83 TFLOPS FP32, ~1008 GB/s, **450 W** de TDP. Son factores de
  ≈2.7 en cómputo, ≈3.4 en ancho de banda y ≈6 en TDP. En un trabajo que trata
  la energía como métrica primaria, un factor 6 en TDP desplaza cualquier
  lectura energética. El propio `experiments.tex:18–20` es más prudente y dice
  *"es el hardware de nube más próximo disponible para su reproducción"*: esa
  es la formulación correcta.
  (b) La comparación anunciada no ocurre. `experiments.tex:186–189` dice
  explícitamente que E16 y E17 —las dos configuraciones heterogéneas de
  UnifiedNN— *"no participan de la comparación entre estrategias ---no hay un
  baseline secuencial equivalente para ellos--- sino únicamente del estudio de
  ablación"*. Y las cargas homogéneas donde sí se compara contra MPS y Ray
  (E01–E15) corren sobre **T4**, no sobre la L4. La frase funde dos campañas
  sobre hardware distinto y promete algo que el Capítulo 5 declara que no hace.
- **Qué haría falta**: reescribir en dos oraciones separadas: (i) la
  reconstrucción se ejecuta sobre L4, el hardware de nube más próximo al del
  trabajo original, con las diferencias de cómputo y potencia declaradas; (ii)
  la comparación contra MPS y Ray se hace sobre las quince cargas homogéneas en
  T4, mientras que las dos configuraciones heterogéneas del *paper* se usan
  únicamente en la ablación.

---

### 9. La limitación no-preemptiva de UnifiedNN está mal descrita y contradice al Capítulo 4

- **Gravedad**: mayor
- **Dónde**: p. 18, `src/related.tex:230–233`
- **Cita**: *"el scheduler incorporado en UnifiedNN es no-preemptivo: una vez
  que el grafo de cómputo conjunto comienza su forward pass, los modelos no
  pueden reasignarse a distintos streams."*
- **El problema**: es incoherente con §4.5, que dice que en UnifiedNN *"el
  paper no menciona en ningún momento el uso de streams CUDA, por lo que los
  kernels de todos los sub-modelos se emiten al default stream"*
  (`method.tex:512–517`). Si no hay *streams*, la no-preemptividad no puede
  consistir en no poder reasignarlos: son dos limitaciones **distintas** que el
  §2.3 fusiona en una. La limitación real, reconocida por los propios autores y
  correctamente enunciada en `method.tex:509–514`, es la granularidad mínima de
  una época, que perjudica a los sub-modelos cortos cuando hay gran disparidad
  en el tiempo por época.
- **Qué haría falta**: enunciar en §2.3 la limitación tal como está en §4.5
  —granularidad de época, sin *streams*, copia completa del modelo híbrido en
  cada finalización— o remitir a §4.5 en lugar de resumirla mal.

---

### 10. §2.4 afirma un vacío en la literatura energética sin criterio de búsqueda y omitiendo el trabajo más directamente competidor

- **Gravedad**: mayor
- **Dónde**: p. 16, `src/related.tex:120–125` y p. 19, `src/related.tex:275–278`
- **Cita**: *"El caso de Zico expone además un límite común a los sistemas de
  esta sección: ninguno de ellos reporta consumo energético."* Y: *"En la
  literatura, la mayoría de los trabajos de compartición de GPU omiten el
  análisis energético o lo reportan solo como potencia media; esta tesina lo
  trata como métrica primaria comparable entre estrategias."*
- **El problema**: son dos afirmaciones de no-existencia sin cita ni criterio
  de búsqueda declarado, y hay al menos un trabajo central ausente que las
  toca en el núcleo: **Zeus** (You, Chung, Chowdhury, NSDI'23, *"Zeus:
  Understanding and Optimizing GPU Energy Consumption of DNN Training"*),
  que caracteriza y optimiza precisamente el compromiso tiempo–energía en
  entrenamiento de DNN sobre GPU (con *batch size* y *power limit* como
  perillas, y una frontera de Pareto explícita). Con Zeus sobre la mesa,
  "cuantificar este compromiso" (`related.tex:264–265`) deja de ser una
  contribución en abstracto y pasa a ser la aplicación de un compromiso ya
  caracterizado a un eje nuevo —la concurrencia entre entrenamientos—, que es
  una tesis perfectamente defendible pero hay que escribirla como tal. Faltan
  además las referencias canónicas de contabilidad energética en ML (Strubell
  et al. 2019; Henderson et al. 2020; Patterson et al. 2021).
- **Qué haría falta**: incorporar Zeus como el antecedente más próximo en el
  eje energético, decir explícitamente qué agrega esta tesina (Zeus optimiza la
  energía de *un* entrenamiento; acá se compara la energía de *estrategias de
  concurrencia* entre varios), y sustituir "la mayoría de los trabajos omiten"
  por una afirmación acotada al conjunto efectivamente revisado en §2.1–§2.3.

---

### 11. HFTA: baseline y cifra mal atribuidos

- **Gravedad**: mayor
- **Dónde**: p. 17, `src/related.tex:178–180`
- **Cita**: *"Evaluado sobre seis arquitecturas de aprendizaje profundo en GPUs
  y TPUs, HFTA reporta aceleraciones de hasta $15.1\times$ respecto de la
  ejecución secuencial de cada job en el mismo acelerador."*
- **El problema**: el resumen de HFTA dice *"achieves up to 15.1× higher
  training throughput vs. **the standard practice of running each job on a
  separate accelerator**"* — el *baseline* es un acelerador por *job*, no la
  ejecución secuencial sobre el mismo dispositivo. Son dos cosas muy distintas
  y el capítulo elige justo la que hace parecer a HFTA menos exigente. Además,
  el 15.1× es un número de **TPU**: en GPU el máximo reportado es 11.50× (§1
  del paper). Confundir *baselines* es especialmente grave en un capítulo cuyo
  argumento vertebral es qué se compara contra qué —es exactamente la crítica
  que el propio §2.3 le hace a UnifiedNN (`related.tex:216–224`).
- **Qué haría falta**: "hasta 11.50× en GPU y 15.13× en TPU frente a ejecutar
  cada *job* en un acelerador separado; y 1.25×–4.72× frente a MPS sobre el
  mismo dispositivo". El segundo número es el relevante para esta tesina y hoy
  no está.

---

### 12. MISO: una media presentada como máximo, y se omite el número que mide el aporte

- **Gravedad**: menor
- **Dónde**: p. 15, `src/related.tex:43–46`
- **Cita**: *"logrando hasta un 49\,\% de reducción en tiempo de completitud de
  jobs respecto de una configuración no particionada."*
- **El problema**: el resumen dice *"MISO achieves 49% and 16% lower **average**
  job completion time than the unpartitioned and optimal static GPU partition
  schemes, respectively"*. Es una media, no un máximo: "hasta un 49\,\%"
  subestima el resultado y lo tipifica mal. Y se omite el 16\,\% frente a la
  partición estática óptima, que es el número que realmente mide lo que MISO
  aporta (la partición no particionada es un *baseline* trivial).
- **Qué haría falta**: "reduce en promedio un 49\,\% el tiempo de completitud
  frente a la GPU sin particionar y un 16\,\% frente a la mejor partición
  estática".

---

### 13. UnifiedNN: el "respectivamente" empareja mal los porcentajes

- **Gravedad**: menor
- **Dónde**: p. 17, `src/related.tex:195–199`
- **Cita**: *"y hasta un 41\,\% y un 52\,\% de reducción, respectivamente,
  frente a PipeDream~\cite{pipedream} y DropIT~\cite{dropit}."*
- **El problema**: el resumen dice *"reduce memory consumption by up to 52% and
  training time by up to 41% when compared to state-of-the-art frameworks"*: el
  41\,\% es **tiempo** y el 52\,\% es **memoria**, ambos frente al conjunto de
  *baselines*, no 41\,\%→PipeDream y 52\,\%→DropIT. Con "respectivamente"
  pegado a los dos nombres de sistema, la lectura natural es la equivocada.
  (La primera mitad de la oración, 81\,\%/53\,\% frente a PyTorch vanilla, sí
  está bien.)
- **Qué haría falta**: "hasta un 41\,\% en tiempo y un 52\,\% en memoria frente
  a los sistemas de referencia con los que se compara (PipeDream y DropIT)".

---

### 14. La cifra de MLPerf Power no está en el paper

- **Gravedad**: menor
- **Dónde**: pp. 18–19, `src/related.tex:253–255`
- **Cita**: *"Abarca plataformas desde microcontroladores hasta datacenters y
  revela diferencias de uno a dos órdenes de magnitud en eficiencia energética
  entre distintas categorías de hardware."*
- **El problema**: el resumen reporta 1841 mediciones reproducibles sobre 60
  sistemas y *"trade-offs between performance, complexity, and energy
  efficiency"*; no enuncia esa cifra. Si sale de una figura, hay que decir cuál.
  Punto adicional a verificar: MLPerf Power es en su mayor parte metodología de
  medición para *benchmarks* de **inferencia** (Inference / Tiny / Mobile), y
  esta tesina mide **entrenamiento**. Usarlo como "el marco metodológico que
  justifica incluir la energía como métrica primaria" (`related.tex:259–260`)
  requiere dar ese paso explícitamente, no darlo por hecho.
- **Qué haría falta**: citar figura o tabla, o reemplazar por la afirmación que
  el paper sí hace; y una oración que salve el salto inferencia→entrenamiento.

---

### 15. Una explicación causal sobre una diferencia que no se mide ni se puede medir

- **Gravedad**: menor
- **Dónde**: p. 17, `src/related.tex:156–158`
- **Cita**: *"Esta diferencia arquitectural explica por qué los speedups
  reportados por Salus o Zico superan frecuentemente los de las estrategias
  evaluadas aquí."*
- **El problema**: compara *speedups* obtenidos sobre hardware distinto,
  *framework* distinto (Salus corre sobre TensorFlow), cargas distintas y
  *baselines* distintos. No es una comparación válida, y "explica" afirma
  causalidad sobre una brecha que nunca se cuantifica. Se agrava porque el
  número de Salus que la sostiene está mal citado (objeción 2) y porque el
  lector, en la p. 17, todavía no vio ningún número propio —los resultados
  llegan en el Capítulo 5— y no se lo remite a ninguno.
- **Qué haría falta**: bajar a "es plausible que esta diferencia arquitectural
  acote lo que pueden lograr los mecanismos evaluados aquí", sin afirmar la
  comparación, o remitir a la sección del Capítulo 5 donde el lector pueda
  contrastar.

---

### 16. Afirmación de no-existencia que sostiene la novedad del diseño cruzado

- **Gravedad**: menor
- **Dónde**: p. 18, `src/related.tex:208–210`
- **Cita**: *"Tanto HFTA como UnifiedNN se evalúan sin este mecanismo, y ningún
  trabajo previo estudia cómo \texttt{torch.compile} interactúa con estrategias
  de concurrencia."*
- **El problema**: es la afirmación que funda la novedad del factor
  "compilación" del diseño cruzado, y va sin ninguna evidencia de búsqueda. La
  parte fáctica sobre HFTA y UnifiedNN es verificable y correcta (HFTA es de
  2021, anterior a PyTorch 2.0); la parte universal ("ningún trabajo previo")
  no.
- **Qué haría falta**: acotarla ("no encontramos trabajos que…") o respaldarla
  con el criterio de búsqueda usado.

---

### 17. Imprecisiones técnicas puntuales

- **Gravedad**: menor
- **Dónde y qué**:
  - **p. 14, `related.tex:34–35`**: *"disponible a partir de la arquitectura
    Ampere (A100, H100)"*. La H100 es **Hopper**, no Ampere. Corresponde "a
    partir de Ampere (A100, A30) y sucesoras (H100)". Vale agregar que la L4,
    que la tesina usa, tampoco soporta MIG —dato relevante para §2.3.
  - **p. 14, `related.tex:13–14`**: *"NVIDIA expone dos mecanismos para
    compartir una GPU entre procesos"*. Deja fuera la multiplexación temporal
    por defecto —que el propio párrafo siguiente usa como referencia y que
    Robroek trata como una de las **tres** formas de colocación
    (`related.tex:59–61`)— y vGPU. La enumeración se contradice sola nueve
    líneas después.
  - **p. 16, `related.tex:104–107`**: *"un patrón temporal predecible durante
    el entrenamiento (acumulación de gradientes, liberación tras el backward
    pass)"*. Lo que crece durante el *forward* y se libera durante el
    *backward* son las **activaciones** intermedias. Los gradientes se acumulan
    *durante* el *backward* y persisten hasta el paso del optimizador. El
    paréntesis describe el patrón al revés.
  - **pp. 17–18, `related.tex:203–207`**: la redacción presenta CUDA Graphs
    como consecuencia automática de `torch.compile`. No lo es: requiere
    `mode="reduce-overhead"`, o captura manual —que es lo que efectivamente
    hace `method.tex:946–968`. Y "eliminando el *overhead* de lanzamiento" es
    absoluto: se sustituye el costo por *kernel* por el de un único *replay*.
    (La misma imprecisión está en §3.4, `prev_concepts.tex:172–176`, fuera de
    mi tramo.)
  - **p. 19, `related.tex:273–275`**: *"NVML reporta la potencia total del
    dispositivo, incluyendo los circuitos de la placa base y la DRAM"*. NVML
    reporta *board power* de la **placa de la GPU** (GPU, VRAM, VRM), no de la
    placa base del host —en español "placa base" es el *motherboard*. Y
    "resolución de milisegundos" (`:271–273`) es optimista: el período de
    refresco del sensor depende de la placa y suele estar en decenas de
    milisegundos; conviene declarar la frecuencia de muestreo efectiva y
    remitir a §3.10.
  - **p. 15, `related.tex:46–49`** (MIGER): *"mejorando tanto la utilización
    como el throughput agregado"* es la única de las cinco descripciones de
    sistemas sin ningún número, sin carga y sin *baseline*. Es la definición de
    atribución vaga.

---

### 18. Ausencias y falta de un cierre comparativo

- **Gravedad**: menor
- **Dónde**: §2.2 (`related.tex:143–158`) y cierre del capítulo (p. 19)
- **El problema**:
  - **§2.2 generaliza sobre tres sistemas.** *"En conjunto, los sistemas de
    planificación de la literatura operan desde adentro del stack"* se apoya en
    Salus, Zico y PipeSwitch. Faltan al menos **AntMan** (OSDI'20), que es el
    ejemplo canónico de gestión de memoria y cómputo *dentro* del *framework*
    para co-ubicar entrenamientos, y **Gandiva** (OSDI'18), que introduce
    *time-slicing*, *packing* y migración para DL. En el eje reciente de
    compartición fina faltan **TGS** (NSDI'23) y **Orion** (EuroSys'24). No
    hace falta cubrirlos a todos, pero tres sistemas no sostienen un "en
    conjunto".
  - **§2.3 no menciona la técnica más cercana al propio mecanismo.** El
    ensamblado de modelos con `torch.func.vmap` + `functional_call` es prior
    art documentado por PyTorch, es exactamente lo que hace el Modelo Unificado
    (`method.tex:620–640`) y la entrada `pytorch_vmap` ya está en el `.bib`. Un
    jurado va a preguntar por qué la comparación con lo existente se hace
    contra HFTA y UnifiedNN pero no contra la receta que publica la propia
    biblioteca.
  - **Los planificadores de HPO paralelo (HyperBand, ASHA, Vizier) no faltan**:
    están tratados en §3.6 (`prev_concepts.tex:261–311`). La ubicación es
    defendible; lo señalo para que no se lea como omisión.
  - **No hay tabla de síntesis.** Nueve sistemas descritos en prosa y ningún
    cuadro que los ponga contra las dimensiones de esta tesina: nivel de la
    pila, hardware, cargas, si mide energía, si publica código, si se compara
    contra MPS. Es lo que haría explícito y verificable el hueco que la tesina
    dice llenar, en vez de dejarlo repartido en seis párrafos.
- **Qué haría falta**: agregar AntMan y Gandiva a §2.2 (dos oraciones cada
  uno), una mención de `vmap`-ensembling en §2.3, y una tabla comparativa al
  cierre del capítulo.

---

## Preguntas de defensa

1. **HFTA tiene código público, se compara contra MPS en GPU (1.25×–4.72×) y su
   régimen de aplicación es exactamente el homogéneo —ensambles, validación
   cruzada, HPO sin cambio de topología— que ustedes reclaman como el aporte de
   esta tesina. ¿Por qué el Modelo Unificado no se mide contra HFTA, cuando sí
   se reimplementó desde cero un sistema sin código publicado?**

2. **§2.2 dice que la tesina "evalúa exclusivamente mecanismos disponibles en
   producción […] directamente aplicables por cualquier equipo sin
   infraestructura adicional". El Modelo Unificado es una reimplementación
   propia con `vmap`, *buckets*, pérdida fusionada y captura manual de CUDA
   Graph. ¿Cómo se sostiene esa frase para la estrategia que es la
   contribución?**

3. **Zico obtiene su ahorro porque las fases de memoria de los *jobs* están
   desfasadas —arranca el *forward* de uno mientras corre el *backward* de
   otro—. En el Modelo Unificado los K sub-modelos avanzan en *lockstep* bajo
   `vmap`, con los picos de activaciones sincronizados. ¿Por qué dicen que "la
   observación de Zico es igualmente aplicable" si la fusión elimina
   precisamente la condición que Zico explota?**

4. **§2.3 dice que la comparación contra MPS y Ray se hace sobre la L4 y sobre
   las dos configuraciones heterogéneas de UnifiedNN. El Capítulo 5 dice que
   E16 y E17 "no participan de la comparación entre estrategias" y que E01–E15
   corren sobre T4. ¿Cuál de las dos descripciones vale, y qué queda entonces
   de la reproducción del trabajo original?**

5. **§2.2 afirma que Ray "no puede interrumpir un *job* en curso", pero la
   carga de HPO usa ASHA y *Median Stopping*, cuya función es detener *trials*.
   ¿Qué quisieron decir exactamente, y afecta eso a la conclusión de que Ray
   "opera desde afuera"?**

6. **El resumen de Salus reporta 3.19× en tiempo medio de completitud, 2.38× en
   utilización en HPO y 7× en utilización de inferencia frente a MPS. El
   capítulo dice "entre 2× y 7× en tiempo de completitud" y "80\,\% frente al
   30\,\%". ¿De dónde salen ese rango y ese par de porcentajes?**

7. **¿Con qué criterio de búsqueda sostienen que "ningún trabajo previo estudia
   cómo `torch.compile` interactúa con estrategias de concurrencia" y que "la
   mayoría de los trabajos de compartición de GPU omiten el análisis
   energético"? En particular, ¿por qué no aparece Zeus (NSDI'23), que
   caracteriza el compromiso tiempo–energía en entrenamiento de DNN sobre
   GPU?**

---

# J03 — informe completo

# Capítulo 3 — Preliminares (pp. 20–29) — revisión

## Veredicto

El capítulo está bien organizado y, en varios tramos —MPS, contextos CUDA, Ray
core, la distinción ocupación/utilización—, es más preciso que lo habitual en una
tesina de grado. Lo frenan tres cosas: (i) la sección que da nombre al Capítulo
("Entrenamiento de redes neuronales") no describe el entrenamiento, de modo que
el lector llega al Modelo Unificado sin autograd, sin paso de optimización y sin
precisión mixta; (ii) la métrica de eficiencia energética se define con unidades
incorrectas y en contradicción con la definición que usa el Capítulo 4, y la
sección de energía —a la que el Capítulo 5 remite explícitamente como
"procedimiento"— no documenta ningún procedimiento; y (iii) hay varias
afirmaciones técnicas sobreextendidas (un único *kernel* por `vmap`, decenas de
µs por lanzamiento, la fórmula de eliminación de HyperBand) sobre las que después
se apoyan conclusiones del Capítulo 5. Ninguna es irreparable, pero las dos
primeras son bloqueantes tal como está el texto.

## Fortalezas

- **La distinción entre ocupación de SM y `gpu_util` de NVML (p. 20)** está bien
  planteada y es la clase de honestidad metodológica que un jurado agradece: el
  texto advierte por adelantado que su propia métrica puede subir sin trabajo
  útil y fija la regla de lectura (junto a *throughput* y energía).
- **La cadena contexto → multiplexación temporal → MPS → fusión (§§3.1, 3.7,
  3.9)** es el hilo argumental correcto y está bien construida: el problema se
  plantea a nivel de contexto CUDA, no a nivel de "frameworks", que es donde la
  mayoría de los trabajos lo dejan.
- **§3.7 es sólida y específica**: la arquitectura de tres procesos, Hyper-Q, el
  espacio de direcciones virtual por cliente en Volta+, la propagación de fallos
  y la comparación con MIG están bien y con la cita adecuada
  (`gilman2021concurrency`, `nvidia_mps`). El punto sobre la T4 sin MIG cierra
  correctamente el espacio de alternativas.
- **§3.8 acierta en lo que más importa**: que `num_gpus=0.5` es una asignación
  *lógica* y no una cuota de VRAM ni de SM es exactamente la propiedad de Ray que
  explica los resultados, y está dicha sin ambigüedad.
- **Las citas verificadas son correctas**: `hyperband` (JMLR 18(185), 2018),
  `asha` (MLSys 2020), `vizier` (KDD 2017), `ray` (OSDI'18), `hfta` (MLSys 2021),
  `ansel2024pytorch2` (ASPLOS'24) coinciden con lo que se les atribuye. La
  descripción de la regla de *Median Stopping* es fiel al paper de Vizier.

## Objeciones

### O1 — La métrica de eficiencia energética está mal definida y contradice al Capítulo 4

- **Gravedad**: bloqueante
- **Dónde**: p. 29, `src/prev_concepts.tex:508-510`
- **Cita**: «La métrica de *eficiencia energética* utilizada en esta tesina es el
  cociente entre el *throughput* agregado y la energía consumida: muestras por
  julio (samples/J).»
- **El problema**: el *throughput* agregado se define en §3.2 como muestras por
  segundo. Dividirlo por una energía en julios da `samples·s⁻¹·J⁻¹`, no
  `samples/J`. La definición y la unidad declarada no son la misma magnitud. Y no
  es un desliz aislado: `src/method.tex:1264-1267` define la misma métrica como
  «cociente entre las muestras procesadas por el grupo y la energía que
  consumió (muestras/J)» —que sí es correcto— y remite a `\S\ref{sec:prev:energy}`
  como la fuente. O sea que el Capítulo 4 apunta a §3.10 para justificar una
  definición que §3.10 da distinta. Toda la §5.4 y la Tabla `summary_energy`
  cuelgan de cuál de las dos se computó.
- **Qué haría falta**: escribir la definición operativa —`E_ef = N_muestras_totales
  / E_total`— y, si se quiere conservar la lectura en términos de *throughput*,
  agregar la identidad correcta: `N/E = (N/T)/(E/T) = throughput / potencia
  media`. Y verificar en el código de `fugue` cuál de las dos se calculó
  realmente, porque no son proporcionales entre experimentos de distinta
  duración.

### O2 — §3.10 no documenta el procedimiento de medición que el Capítulo 5 dice que documenta

- **Gravedad**: bloqueante
- **Dónde**: pp. 28–29, `src/prev_concepts.tex:492-506`
- **Cita**: «se mide a través de la interfaz NVML […] que expone la potencia
  instantánea del dispositivo en vatios mediante muestreo periódico. […] La
  frecuencia de muestreo determina la precisión de la estimación.»
- **El problema**: `src/experiments.tex:25-26` dice «La energía se mide mediante
  NVML (`pynvml`), cuyo procedimiento se detalla en \S\ref{sec:prev:energy}», y
  `src/method.tex:143` solo agrega «un hilo de fondo que muestrea la interfaz
  NVML a intervalos regulares». En ningún lado aparece el intervalo. Faltan,
  además, todos los datos que hacen falta para creerle a la cifra:
  1. **Qué función se llama**: `nvmlDeviceGetPowerUsage` devuelve miliwatts, y su
     valor no es la potencia instantánea sino un promedio interno del *firmware*
     sobre una ventana; muestrear más rápido que esa ventana devuelve valores
     repetidos y no mejora la estimación. El texto afirma "potencia instantánea",
     que es incorrecto.
  2. **Exactitud**: NVML documenta un error del orden de ±5 % de la potencia de
     placa. Con diferencias reportadas en el Capítulo 5 del orden del 5–10 %, el
     error del instrumento es del mismo orden que el efecto.
  3. **Qué incluye la lectura**: es potencia *de placa* (GPU + GDDR6 +
     alimentación de la placa), no de los SMs, y no incluye CPU, RAM del *host*
     ni pérdidas de la fuente. El texto dice "el consumo energético de una GPU"
     sin acotar el límite del sistema.
  4. **Línea de base**: la T4 es una placa de 70 W con ~10–16 W en reposo. Sobre
     corridas cortas el ocioso domina. No se dice si se resta y, si no se resta,
     la comparación entre estrategias de distinta duración está sesgada a favor
     de la más rápida por un término que no es trabajo.
  5. **Estado térmico y de reloj**: la T4 en nube regula frecuencia por
     temperatura y por límite de potencia. Estrategias de distinta duración
     miden en estados térmicos distintos.
- **Qué haría falta**: dar el intervalo de muestreo en milisegundos, la función
  NVML usada, la exactitud declarada por NVIDIA, el límite del sistema medido, y
  decir si se resta el ocioso. Con eso, el §3.10 pasa a ser reproducible; sin
  eso, la métrica de energía —una de las cinco primarias— no lo es.

### O3 — §3.2 se llama "Entrenamiento de redes neuronales" y no describe el entrenamiento

- **Gravedad**: mayor
- **Dónde**: pp. 21–22, `src/prev_concepts.tex:81-115`; promesa en
  `src/prev_concepts.tex:4-5`
- **Cita**: la introducción anuncia «después qué es un entrenamiento ---su bucle,
  su carga de datos y la compilación estática que PyTorch le aplica---»; la
  sección arranca con «De los aspectos del entrenamiento, el que gobierna cuántos
  trabajos caben simultáneamente en una GPU es la huella de memoria».
- **El problema**: no hay bucle de entrenamiento, no hay *forward*/*backward*/paso
  del optimizador, no hay grafo de autograd, no hay definición de época ni de
  iteración. La sección es un desglose de VRAM con otro título. Esto no es
  estético: tres piezas del aporte propio se explican sobre conceptos que este
  capítulo debía instalar y no instala.
  - La **pérdida fusionada** (`fused loss`) se nombra en `prev_concepts.tex:255`
    como una de las cuatro extensiones del Modelo Unificado, pero su mecanismo
    —un único `backward()` sobre la suma de las K pérdidas recorre los K
    sub-grafos en una sola pasada, por linealidad de la derivada— requiere saber
    qué es el grafo de autograd. El Apéndice lo deriva (`appendix.tex:104-155`),
    pero el lector llega ahí sin la base.
  - Las **activaciones retenidas para el *backward*** son el término dominante de
    la huella de memoria que la propia §3.2 desglosa, y no se explica *por qué*
    se retienen (porque autograd las necesita para el gradiente), que es lo que
    hace que la huella crezca con `b` y no con `P`.
  - **`retain_graph` / liberación del grafo** y **acumulación de gradientes**
    quedan fuera, y son justamente los mecanismos que distinguen un `backward`
    fusionado de K `backward` independientes.
- **Qué haría falta**: media página con el bucle canónico (*forward* → pérdida →
  `backward` → `step` → `zero_grad`), la noción de grafo dinámico de autograd
  construido en el *forward* y consumido en el *backward*, y de ahí derivar la
  retención de activaciones. Con eso, §3.4 (que ya habla de "diferencia el grafo
  hacia adelante y hacia atrás") y §3.9 (pérdida fusionada) se apoyan en algo.

### O4 — La precisión mixta no existe en el Capítulo 3, y el resto de la tesina la usa

- **Gravedad**: mayor
- **Dónde**: p. 21, `src/prev_concepts.tex:90-91` («Para un modelo con $P$
  parámetros en precisión de 32~bits (float32), el consumo mínimo se desglosa
  aproximadamente como:»); p. 23, `src/prev_concepts.tex:169-170`
- **Cita**: «aprovechamiento de instrucciones matriciales de las Tensor Cores.»
- **El problema**: la tesina entrena en precisión mixta —`src/method.tex:739-760`
  la introduce como decisión de diseño, `amp` forma parte de la clave de
  homogeneidad (`method.tex:562-563`), y `experiments.tex:1206` la usa para
  explicar diferencias numéricas entre corridas—. Pero:
  1. El modelo de huella de memoria de §3.2 está escrito íntegramente en fp32.
     Bajo AMP las activaciones pasan a fp16 (mitad de bytes) y aparecen la copia
     maestra fp32 y el `GradScaler`. El modelo que §3.2 ofrece **no es** el modelo
     que necesita el estimador de paralelismo de §4.6, que es quien decide
     cuántos *jobs* entran.
  2. La mención a las Tensor Cores en §3.4 solo es cierta *bajo AMP*: la T4 es
     Turing, no tiene TF32 (introducido en Ampere), de modo que un `matmul` fp32
     no puede usar Tensor Cores. Tal como está escrito, se le atribuye a
     `torch.compile` una optimización que en fp32 sobre la T4 no ocurre.
- **Qué haría falta**: un párrafo de precisión mixta en §3.2 (qué se pasa a
  fp16, qué queda en fp32, `GradScaler`, y el desglose de memoria resultante) y
  condicionar la frase sobre Tensor Cores a la precisión usada.

### O5 — El número de VRAM de ResNet-50 contradice los experimentos de la propia tesina

- **Gravedad**: mayor
- **Dónde**: p. 22, `src/prev_concepts.tex:105-109`
- **Cita**: «un modelo como ResNet-50 ocupa aproximadamente 5~GB de VRAM por
  *job* con $b=32$ y optimizador Adam; un MLP de $10^5$ parámetros apenas supera
  los 50~MB.»
- **El problema**: tres cosas.
  1. **No cierra con los experimentos.** E04 y E11 corren **cinco** ResNet-50
     concurrentes (`experiments.tex:90,98`) sobre una T4 de 16 GB
     (`experiments.tex:12-13`). A 5 GB por *job* eso da 25 GB. O el número está
     mal, o los experimentos no cabrían. La explicación es que los 5 GB
     corresponden a entradas de 224×224 (ImageNet) y la tesina usa CIFAR de
     32×32, ~49× menos área de activación — pero el texto no lo dice, y la cifra
     queda como un dato que el propio Capítulo 5 desmiente.
  2. **El desglose omite la resolución de entrada.** Dice «Activaciones: dependen
     del tamaño del *minibatch* $b$ y de la profundidad de la red». Para una CNN
     el término dominante es `b × H × W × C` por capa: la resolución espacial
     pesa más que la profundidad. Sin ella el modelo no predice nada útil.
  3. **El desglose omite el costo por proceso.** Los 50 MB del MLP no salen del
     desglose ($10^5$ parámetros × 16 B ≈ 1.6 MB con Adam). Lo que falta es el
     contexto CUDA + los *handles* de cuBLAS/cuDNN + el *caching allocator*, que
     en una T4 son del orden de cientos de MB **por proceso**. Esa es justamente
     la cantidad sobre la que se apoya el argumento central de §3.9 («Las
     estructuras del runtime CUDA se replican una vez por proceso») y el
     estimador de §4.6, y el capítulo nunca la cuantifica.
- **Qué haría falta**: dar la cifra con su resolución de entrada y su fuente (o
  medirla), agregar la resolución al desglose de activaciones, y agregar un ítem
  «contexto CUDA + *allocator*: ~X MB por proceso» con una medición propia. Ese
  ítem es el que da sentido cuantitativo a la fusión de modelos.

### O6 — Ray no encaja en la dicotomía que plantea §3.1, y el capítulo no lo resuelve

- **Gravedad**: mayor
- **Dónde**: p. 21, `src/prev_concepts.tex:73-78`; contra p. 20,
  `src/prev_concepts.tex:7-8`
- **Cita**: «ejecutar varios entrenamientos a la vez sobre una misma GPU exija una
  de dos cosas: un mecanismo que unifique los contextos […] o bien alojar todos
  los entrenamientos dentro de un único proceso y un único contexto». La
  introducción, nueve líneas antes: «los tres mecanismos con que esos grupos
  pueden compartir una misma GPU ---MPS, Ray y la fusión de modelos---».
- **El problema**: son dos o son tres. Y según la propia §3.8, cada actor de Ray
  «lanza un proceso del sistema operativo aislado, con su propio intérprete
  Python y su propio contexto CUDA» (`prev_concepts.tex:391-393`), sin MPS
  (`experiments.tex:36-38` lo confirma: «Ray y el Modelo Unificado en modo
  *default* y sin MPS»). Es decir: Ray **no** unifica contextos y **no** aloja los
  entrenamientos en un proceso único, de modo que por el argumento de §3.1 sus
  *jobs* se multiplexan temporalmente igual que el caso por defecto. Ray no es un
  mecanismo de compartición de GPU: es un orquestador de procesos que corren bajo
  multiplexación temporal, con la ventaja ortogonal de la planificación adaptativa.
  El Capítulo 5 lo dice al pasar («contrasta dos formas completas de compartir el
  dispositivo ---solapamiento espacial de *kernels* frente a multiplexación
  temporal de contextos---», `experiments.tex:42-44`), pero el capítulo que debía
  instalar el marco conceptual lo deja como contradicción interna.
- **Qué haría falta**: cerrar §3.1 diciendo explícitamente que hay dos mecanismos
  de compartición *del dispositivo* (unificar contextos, unificar procesos) y un
  tercer eje, ortogonal, de *orquestación* (Ray), que no cambia el modo de
  compartición sino qué y cuándo se lanza. Con eso la comparación de cuatro
  estrategias del Capítulo 5 queda bien encuadrada en vez de sugerir que se
  comparan cuatro mecanismos del mismo tipo.

### O7 — Ray Tune, que es una de las cuatro estrategias comparadas, no se introduce

- **Gravedad**: mayor
- **Dónde**: p. 27, §3.8 completa; p. 25, `src/prev_concepts.tex:294-295`
- **Cita**: en §3.6, sobre ASHA: «es el *scheduler* recomendado por Ray Tune para
  la mayoría de los escenarios prácticos» —primera y única aparición de "Ray Tune"
  en el capítulo, veinte páginas antes de que se explique qué es—.
- **El problema**: §3.8 se titula "Arquitectura de Ray" y cubre Ray *core* (tasks,
  actores, GCS, Plasma, raylet). Ray Tune no aparece: ni `Tuner`/`Trainable`, ni
  `resources_per_trial`, ni —lo que más importa— **el mecanismo de
  pausa/checkpoint/restauración de *trials***. Ese mecanismo es indispensable
  para leer los resultados: `src/method.tex:306-307` dice que un *trial* «se pausa
  guardando un *checkpoint*», y las promociones de ASHA entre *rungs* implican
  serializar y restaurar estado de modelo y optimizador a disco, con su costo de
  tiempo y su ciclo de asignación/liberación de VRAM. La estrategia Ray se compara
  contra las otras tres sin que el lector sepa qué está pagando. Además, `raytune`
  (Liaw et al. 2018) existe en `tesina.bib` y está citado en `introduction.tex:39`,
  `motivation.tex:30` y `method.tex:264`, pero no en el Capítulo 3, que es donde
  correspondía.
- **Qué haría falta**: una subsección "Ray Tune" en §3.8 con: `Trainable` y
  `Tuner`, la relación *trial* ↔ actor, `resources_per_trial`, el límite de
  concurrencia, y el ciclo de pausa/*checkpoint*/reanudación sobre el que operan
  los planificadores de §3.6. Citando `raytune`.

### O8 — La regla de eliminación de HyperBand está mal, y la notación se rompe

- **Gravedad**: mayor
- **Dónde**: p. 25, `src/prev_concepts.tex:274-280`
- **Cita**: «el bracket $s$ lanza $n_s$ configuraciones que reciben inicialmente
  $r_s$ recursos cada una. Al finalizar cada *rung* (nivel de recurso), se
  eliminan los $\lfloor (1-1/\eta)\cdot n \rfloor$ *trials* con peor
  rendimiento».
- **El problema**: dos errores en dos renglones.
  1. **La fórmula no es la de Successive Halving.** SHA conserva
     $\lfloor n_i/\eta \rfloor$ y elimina el resto, es decir
     $n_i - \lfloor n_i/\eta \rfloor$. Eso no es igual a
     $\lfloor (1-1/\eta)\,n_i \rfloor$ en general, porque el piso no distribuye.
     Con $n=5,\ \eta=3$: lo correcto conserva $\lfloor 5/3 \rfloor = 1$ y elimina
     4; la fórmula del texto elimina $\lfloor 3.33 \rfloor = 3$. Un *trial* de
     diferencia con $K=6$ *trials* (E12, E13) no es despreciable.
  2. **La notación se rompe**: se acaban de definir $n_s$ y $r_s$ y la fórmula usa
     $n$ pelado, que no está definido y no puede ser $n_s$ (el número de
     supervivientes cambia en cada *rung*; hace falta $n_i$, que nunca se
     introduce). Tampoco se da $r_s = R\,\eta^{-s}$ ni $s_{\max} = \lfloor
     \log_\eta R \rfloor$, de modo que el lector no puede reconstruir el bracket.
  3. Menor, en el mismo párrafo: «HyperBand corre múltiples brackets **en
     paralelo**». En Li et al. el bucle externo sobre $s$ es secuencial (de
     $s_{\max}$ a 0); la paralelización de brackets es una decisión de
     implementación, no del algoritmo.
- **Qué haría falta**: escribir «sobreviven $\lfloor n_i/\eta \rfloor$ de los
  $n_i$ *trials* del *rung* $i$», definir $n_i$ y $r_i$ por recurrencia, y decir
  "de forma secuencial sobre $s$, aunque las implementaciones los paralelizan".

### O9 — `vmap` no despacha "un único kernel", y el argumento de ocupación de §3.9 se apoya en eso

- **Gravedad**: mayor
- **Dónde**: p. 23, `src/prev_concepts.tex:196-198`; p. 28,
  `src/prev_concepts.tex:453-455`
- **Cita**: «permiten apilar los parámetros de $K$ sub-modelos en un único tensor
  y despachar **un único kernel vectorizado** en lugar de $K$ forwards
  independientes»; y «un único *kernel* de $K \cdot b$ muestras aprovecha las
  primitivas optimizadas del hardware».
- **El problema**: `vmap` no fusiona un *forward pass* en un *kernel*. Es una
  transformación que reescribe **cada operador** en su versión por lotes (p. ej.
  `linear` → `bmm`, convoluciones agrupadas). El *forward* vectorizado sigue
  lanzando aproximadamente tantos *kernels* como el modelo original, cada uno
  sobre $K\cdot b$ muestras en vez de $b$. Además `vmap` no tiene regla de
  *batching* para todos los operadores: cuando falta, hace *fallback* a un bucle,
  que es el caso patológico. Lo correcto es «una única invocación **por operador**
  sobre $K\cdot b$ muestras en lugar de $K$ invocaciones de $b$». Importa porque
  §3.9 deduce de ahí que «la ganancia es de ocupación», y con la formulación
  correcta la ganancia se reparte entre tres efectos distintos —menos lanzamientos,
  *tiles* de GEMM mejor llenos, y sí, más *warps* residentes— que el Capítulo 5
  no separa.
- **Qué haría falta**: corregir la frase en los dos lugares, mencionar el
  *fallback* a bucle cuando no hay regla de *batching*, y mencionar
  `torch.func.stack_module_state`, que es el compañero canónico de
  `vmap`+`functional_call` para apilar los parámetros.

### O10 — El *overhead* de lanzamiento de *kernel* está sobreestimado en un orden de magnitud

- **Gravedad**: mayor
- **Dónde**: p. 23, `src/prev_concepts.tex:174-176`
- **Cita**: «En modo *eager*, cada operación lanzada desde la CPU genera una
  llamada al *driver* (**decenas de µs** de *overhead* por *kernel*).»
- **El problema**: el costo de lanzamiento de un *kernel* CUDA es de unos pocos
  microsegundos —del orden de 2–5 µs a nivel de *driver*, y ~5–10 µs extremo a
  extremo desde Python en PyTorch *eager*—, no decenas. Con "decenas de µs" un
  paso de entrenamiento de 200 *kernels* costaría varios milisegundos solo en
  lanzamientos, lo que haría que la ganancia esperada de CUDA Graphs fuese mucho
  mayor que la que el Capítulo 5 mide, y deja al autor argumentando contra su
  propio dato.
- **Qué haría falta**: «unos pocos µs por *kernel*», con la cita
  correspondiente, y —dado que la magnitud es central para justificar la rama de
  compilación— una medición propia del costo de lanzamiento en la T4.

### O11 — CUDA Graphs se presentan como automáticas cuando no lo son

- **Gravedad**: mayor
- **Dónde**: p. 23, `src/prev_concepts.tex:172-174`
- **Cita**: «Una optimización adicional habilitada por `torch.compile` en la rama
  de compilación del Modelo Unificado son los *CUDA Graphs*.»
- **El problema**: `torch.compile()` con los valores por defecto **no** captura
  CUDA Graphs. Hace falta `mode="reduce-overhead"` (o el *backend* `cudagraphs`).
  Como está escrito, quien intente reproducir la rama de compilación del Modelo
  Unificado no obtendrá CUDA Graphs y no entenderá por qué no reproduce los
  números. Falta además la otra restricción, tan dura como la de la forma: las
  direcciones de los tensores de entrada deben ser estables, razón por la cual la
  integración de Inductor copia las entradas a *buffers* estáticos —lo que tiene
  su propio costo en VRAM, relevante para una tesina cuyo eje es la VRAM—.
- **Qué haría falta**: nombrar el `mode` requerido, mencionar la estabilidad de
  direcciones y sus *buffers* estáticos, y decir en qué configuraciones
  experimentales se activó.

### O12 — Faltan *guards*, *graph breaks* y recompilaciones; el Capítulo 5 los invoca

- **Gravedad**: mayor
- **Dónde**: p. 23, `src/prev_concepts.tex:162-164` y `201-205`
- **Cita**: «*TorchDynamo* captura el bytecode Python y extrae el grafo de
  operaciones PyTorch **mediante JIT tracing**».
- **El problema**:
  1. Describir Dynamo como "JIT tracing" es precisamente lo que Dynamo *no* es:
     su aporte frente a `torch.jit.trace` es la evaluación simbólica del bytecode
     con **guards** y **graph breaks**, que es lo que le permite manejar el
     dinamismo de Python sin retrazar. La frase invierte la contribución del
     sistema que se cita (`ansel2024pytorch2`, cuyo título es literalmente
     *Dynamic Python Bytecode Transformation*).
  2. No se mencionan las **recompilaciones**: cuando cambia una forma o el valor
     de un *guard*, Dynamo recompila; superado `cache_size_limit` (8 por defecto)
     cae a *eager* de forma silenciosa. `src/experiments.tex:1372` usa
     explícitamente las recompilaciones para explicar un resultado, sin que el
     capítulo de preliminares las haya introducido.
  3. No se menciona la **caché en disco de Inductor**. Como cada combinación se
     corre tres veces (`experiments.tex:52-53`), la primera repetición paga la
     compilación completa y las siguientes aciertan en caché. Reportar la media
     de tres corridas mezcla dos regímenes distintos de costo de *warm-up*.
- **Qué haría falta**: reemplazar "JIT tracing" por la descripción correcta
  (transformación de bytecode con *guards*; *graph breaks* que parten el grafo),
  agregar un párrafo de recompilaciones con el límite de caché, y decir si la
  caché de Inductor se limpiaba entre repeticiones.

### O13 — "La amortización del *warm-up*" se afirma como necesaria, y no lo es

- **Gravedad**: mayor
- **Dónde**: p. 23, `src/prev_concepts.tex:203-205`
- **Cita**: «En experimentos de entrenamiento cortos, este costo puede superar la
  ganancia; en entrenamientos de duración suficiente, el ahorro por iteración
  amortiza el *warm-up*.»
- **El problema**: la segunda cláusula presupone que el ahorro por iteración es
  positivo. Si el paso compilado no es más rápido que el *eager* —caso perfectamente
  posible para modelos chicos donde no hay fusión rentable, o cuando la
  compilación cambia la selección de *kernels* a peor— ninguna duración amortiza
  nada: el costo total compilado supera al *eager* para todo $T$. La afirmación
  correcta es que existe un **punto de equilibrio** $T^\* = C_{\text{warm-up}} /
  \Delta_{\text{iter}}$ **cuando $\Delta_{\text{iter}} > 0$**, y que el signo de
  $\Delta_{\text{iter}}$ es empírico y depende de la estrategia. Tal como está, el
  capítulo instala como verdad a priori lo que el Capítulo 5 tendría que
  demostrar caso por caso.
- **Qué haría falta**: enunciar el punto de equilibrio con su condición de
  existencia, y remitir al Capítulo 5 para el signo de $\Delta_{\text{iter}}$ en
  cada estrategia.

### O14 — §3.7 usa "utilización" con un sentido que §3.1 acababa de prohibir

- **Gravedad**: mayor
- **Dónde**: p. 26, `src/prev_concepts.tex:350-352`
- **Cita**: «si el cliente~A ocupa el 40\% de los SMs y el cliente~B otro 40\%,
  ambos ejecutan al mismo tiempo, alcanzando un **80\% de utilización
  agregada**.»
- **El problema**: §3.1 define la utilización de NVML como una *fracción de
  tiempo* con al menos un *kernel* activo, y advierte que no es ocupación. Acá se
  la usa como una *fracción de recursos espaciales*, aditiva entre clientes. Con
  la definición de §3.1, ese escenario da ~100 % de utilización, no 80 %, tanto si
  los clientes se solapan como si se alternan —que es exactamente la ambigüedad
  que §3.1 quería evitar—. Es el caso de manual de "notación definida de un modo y
  usada de otro", y aparece en la sección de la estrategia cuyos números de
  `gpu_util` el Capítulo 5 discute.
- **Qué haría falta**: reescribir el ejemplo en términos de *slots* de SM o de
  ocupación agregada, sin usar la palabra "utilización", que en este documento ya
  tiene un referente fijado.

### O15 — `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE`: se introduce sin su semántica, y el Capítulo 4 le atribuye una que el Capítulo 3 no sostiene

- **Gravedad**: mayor
- **Dónde**: p. 26, `src/prev_concepts.tex:357-359`
- **Cita**: «permite limitar la fracción de *slots* de SM que puede usar cada
  cliente, con enforcement a nivel de hardware en el descriptor de cola de
  trabajo.»
- **El problema**: §3.7 no dice si el límite es una **cota superior** o una
  **reserva**, ni qué valor usa la tesina. Y esa distinción es la que sostiene la
  advertencia central de la estrategia MPS: `src/method.tex:128-131` afirma que
  «la capacidad que un proceso pequeño no utiliza **no se redistribuye** entre los
  demás, de modo que queda ociosa», y de ahí concluye que «los resultados de MPS
  deben leerse como una **cota inferior**». Esa lectura —no redistribución— es una
  afirmación fuerte sobre el comportamiento del planificador de SMs bajo MPS, no
  está citada en ninguno de los dos capítulos, y la documentación de NVIDIA
  describe el ajuste más bien como un límite por cliente que como una partición
  reservada. Si la interpretación de §4.2 fuera incorrecta, la lectura de todos
  los resultados de MPS cambia de signo.
- **Qué haría falta**: en §3.7, decir el valor usado (aparentemente $100/k$), citar
  la sección de la documentación de MPS que define la semántica, y —dado que de
  esto depende una conclusión— medirlo: dos clientes con 50 % cada uno, uno de
  ellos ocioso, y ver si el otro supera su 50 %.

### O16 — «la única observable de ocupación disponible sin instrumentar el código» es falso

- **Gravedad**: mayor
- **Dónde**: p. 20, `src/prev_concepts.tex:37-39`
- **Cita**: «`gpu_util` es una de las métricas que se reportan, y es **la única
  observable de ocupación disponible sin instrumentar el código**.»
- **El problema**: DCGM (NVIDIA Data Center GPU Manager) expone, en su API de
  métricas de *profiling*, `DCGM_FI_PROF_SM_ACTIVE` y
  `DCGM_FI_PROF_SM_OCCUPANCY` —fracción de SMs con al menos un *warp* residente y
  ocupación media de *warps*, respectivamente—, a nivel de dispositivo, sin tocar
  la aplicación y sin serializar lanzamientos, porque usa muestreo multiplexado de
  contadores en vez de *replay* de *kernels*. Está soportado desde Volta, y la T4
  es Turing. El Capítulo 5 refuerza la afirmación en términos más fuertes
  (`experiments.tex:61-64`: medir ocupación espacial «exigiría contadores de nivel
  *profiler* (`ncu`, CUPTI), que serializan los lanzamientos»), lo cual es cierto
  para Nsight Compute pero no para DCGM. Un jurado con formación en GPU lo va a
  levantar de inmediato, y duele porque §3.1 identifica correctamente la
  limitación de `gpu_util` y después descarta la herramienta que la resolvía.
- **Qué haría falta**: o bien medir `SM_ACTIVE`/`SM_OCCUPANCY` con DCGM en al menos
  un experimento representativo —lo que convertiría la principal amenaza a la
  validez de §5.5 en un resultado—, o bien acotar la afirmación a «la única
  disponible en la instrumentación adoptada» y justificar por qué no se usó DCGM.

### O17 — La HPO se clasifica como carga homogénea con una definición que la vuelve heterogénea

- **Gravedad**: mayor
- **Dónde**: p. 24, `src/prev_concepts.tex:214-216` y `237-239`
- **Cita**: «Los tres primeros son *homogéneos*: todos los *jobs* del grupo
  entrenan el mismo modelo sobre el mismo *dataset*» / «La HPO busca la
  configuración de hiperparámetros (tasa de aprendizaje, **tamaño de
  *minibatch*, arquitectura**, etc.)».
- **El problema**: si el espacio de búsqueda incluye la arquitectura, los *jobs*
  no entrenan el mismo modelo y la carga no es homogénea por la definición dada
  dos párrafos antes. Peor: los dos mecanismos del aporte propio dejan de
  aplicar. `vmap` «exige que todos los sub-modelos apilados tengan idéntica
  estructura de parámetros» (`prev_concepts.tex:462-464`), lo que excluye variar
  la arquitectura; y CUDA Graphs exigen forma de tensor constante
  (`prev_concepts.tex:180-184`), lo que excluye variar el tamaño de *minibatch*.
  El Capítulo 4 restringe el espacio en la práctica —`method.tex:536` habla de
  «*jobs* con distintos hiperparámetros (tasa de aprendizaje, semilla)»— pero el
  Capítulo 3 no lo dice, de modo que promete una carga de trabajo más general que
  la que el Modelo Unificado puede tratar. Ese hueco es exactamente por donde
  entra la pregunta "¿y si el espacio de búsqueda incluye la arquitectura?".
- **Qué haría falta**: acotar el espacio de búsqueda en §3.5 («hiperparámetros que
  no alteran la estructura de parámetros ni la forma de los tensores: tasa de
  aprendizaje, semilla, *weight decay*…»), y decir explícitamente que variar
  arquitectura o tamaño de lote convierte a la HPO en una carga heterogénea, que
  es el caso de §3.9/§4.5 con *buckets*.

### O18 — §3.6 confunde "planificador" con "método de HPO"

- **Gravedad**: menor (mayor si el jurado es de AutoML)
- **Dónde**: p. 25, `src/prev_concepts.tex:264-269`
- **Cita**: «Los planificadores adaptativos formalizan el problema como una
  asignación de un *presupuesto* […] entre configuraciones candidatas.»
- **El problema**: falta la otra mitad del sistema. En Ray Tune el `search_alg`
  (aleatorio, grilla, TPE/Optuna, bayesiano) es lo que *genera* las
  configuraciones y el `scheduler` solo decide cuáles siguen; el capítulo nunca
  nombra el generador, de modo que el lector no sabe qué produjo los *trials* de
  E12–E15 ni si las comparaciones entre planificadores comparten el mismo conjunto
  de configuraciones. Falta también el límite de concurrencia
  (`max_concurrent_trials`), que es la perilla que interactúa directamente con el
  tema de la tesina. Y como panorama de planificadores, quedan afuera BOHB
  (Falkner et al. 2018 — Hyperband + modelo bayesiano, disponible en Ray Tune) y
  PBT, que es el único que rompe la independencia entre *trials* que §3.5 afirma;
  su ausencia debilita la frase «los planificadores modernos introducen
  dependencias entre *trials*» (`prev_concepts.tex:242-244`), que se queda sin el
  ejemplo más claro.
- **Qué haría falta**: un párrafo que separe `search_alg` de `scheduler`, diga cuál
  se usó, y agregue una línea sobre BOHB y PBT aunque sea para descartarlos.

### O19 — `pin_memory=True` por sí solo no solapa la transferencia

- **Gravedad**: menor
- **Dónde**: p. 22, `src/prev_concepts.tex:136-139`
- **Cita**: «`pin_memory=True` asigna los tensores en *memoria fija* […], lo que
  permite que la transferencia *host*→*device* ocurra vía DMA sin intervención de
  la CPU y **se solape** con el cómputo del *minibatch* anterior en la GPU.»
- **El problema**: la memoria fija es condición **necesaria** pero no suficiente.
  Sin `non_blocking=True` en el `.to(device)` correspondiente, la copia es
  sincrónica y no hay solape alguno, por más que el buffer esté *pinned*. Y aun
  con ambos, el solape real requiere que la copia y el cómputo estén en *streams*
  distintos. Tal como está redactado, un lector que active `pin_memory` y no vea
  mejora no tiene forma de saber qué le falta.
- **Qué haría falta**: agregar la condición `non_blocking=True` y decir qué valores
  usó la tesina (relevante porque §3.3 declara al DataLoader como confounder del
  paralelismo).

### O20 — La definición de ocupación es imprecisa y su segundo ejemplo no se sostiene

- **Gravedad**: menor
- **Dónde**: p. 20, `src/prev_concepts.tex:27-35`
- **Cita**: «La *ocupación* de un SM mide la proporción de warps activos respecto
  del **máximo teórico del dispositivo** […] o alta ocupación y baja utilización
  si hay muchos períodos de espera de datos.»
- **El problema**: dos cosas. (a) La ocupación se define **por SM**: *warps*
  residentes en un SM sobre el máximo de *warps* residentes **de ese SM**, no del
  dispositivo; y su techo lo fijan los registros por hilo, la memoria compartida
  por bloque y el tamaño de bloque, no "cuán bien el compilador y el programador
  explotan el paralelismo" —hay *kernels* de altísimo rendimiento con ocupación
  baja a propósito—. (b) El segundo ejemplo es incoherente: durante un período de
  espera de datos no hay *kernel* residente, luego la ocupación instantánea es
  cero, no alta. Solo tiene sentido si se aclara que la ocupación se promedia
  *condicionada a que haya kernel en ejecución*, que es como la reportan las
  herramientas.
- **Qué haría falta**: «*warps* residentes por SM sobre el máximo de *warps*
  residentes por SM», mencionar registros/memoria compartida como sus límites, y
  aclarar que la ocupación se mide condicionada a ejecución.

### O21 — Semántica de *streams*: falta lo que §4.5 necesita

- **Gravedad**: menor
- **Dónde**: p. 21, `src/prev_concepts.tex:46-61`; p. 28,
  `src/prev_concepts.tex:466-472`
- **Cita**: «cada *bucket* se emite a un *stream* CUDA distinto […] de modo que
  sus *kernels* puedan solaparse en los SMs.»
- **El problema**: se presenta el solape como consecuencia automática de usar
  *streams* distintos, y hay tres condiciones que no se mencionan y que el Modelo
  Unificado tiene que cumplir: (a) el ordenamiento entre *streams* requiere
  eventos explícitos —`torch.cuda.Event` / `wait_stream`—, no hay orden implícito;
  (b) el *caching allocator* de PyTorch es **consciente del stream**: un tensor
  asignado en un *stream* y usado en otro necesita `record_stream()` o se corre una
  condición de carrera silenciosa que corrompe datos sin fallar; (c) con un único
  hilo de Python lanzando los *buckets* en serie, el solape solo se materializa si
  los *kernels* del primer *bucket* siguen encolados cuando se lanza el segundo —
  con *kernels* cortos el solape puede ser nulo, que es justamente el régimen de
  modelos chicos que la tesina estudia—. Además, "ambient *stream*" no es
  terminología de PyTorch (la documentación dice *current stream*), y el término se
  redefine en `method.tex:866`, duplicando la definición.
- **Qué haría falta**: agregar sincronización por eventos, `record_stream` y la
  limitación del hilo de lanzamiento único; unificar el término con la
  documentación citada y definirlo una sola vez.

### O22 — Objeciones menores acumuladas

- **Gravedad**: menor
- **Dónde y problema** (cada una con su cita corta):
  1. **p. 28, `prev_concepts.tex:452`** — «matemáticamente equivalente a las $K$
     operaciones individuales». Cierto en aritmética exacta, **no** en punto
     flotante: el orden de reducción y la selección de *kernel* cambian, de modo
     que el Modelo Unificado no reproduce bit a bit al secuencial. Como el
     Capítulo 5 compara *accuracy* entre estrategias, la salvedad numérica
     corresponde acá. (El Apéndice cubre el álgebra de la pérdida fusionada,
     `appendix.tex:104-155`, pero no la numérica.)
  2. **p. 28, `prev_concepts.tex:466-467`** — «Cuando los modelos no comparten
     forma **no existe operador en lote posible**». Sobreextendido: existen
     *padding*, GEMM agrupado y *nested tensors*. Lo correcto es que `vmap` no
     aplica.
  3. **p. 27, `prev_concepts.tex:408-410`** — «El estimador de paralelismo de esta
     tesina es **el único mecanismo** que previene que el consumo total de VRAM
     exceda la capacidad disponible». Falso en general:
     `torch.cuda.set_per_process_memory_fraction` y, bajo MPS,
     `CUDA_MPS_PINNED_DEVICE_MEM_LIMIT` hacen eso. Debería decir "el único
     empleado en esta tesina".
  4. **p. 27, `prev_concepts.tex:415-416`** — «un *overhead* de entre 200 y 400~MB
     de RAM»: sin cita ni medición. Y la RAM no es el recurso escaso de esta
     tesina; el número que hace falta es el costo en **VRAM** del contexto CUDA
     por actor.
  5. **p. 27, `prev_concepts.tex:420-427`** — la subsección «Actores vs.
     `multiprocessing.Pool`» no se usa después: `multiprocessing` no aparece en
     ningún otro `.tex`. Concepto introducido y no utilizado.
  6. **p. 25, `prev_concepts.tex:302-303`** — «resulta **menos agresivo que ASHA**,
     ya que solo elimina *trials* claramente por debajo del **promedio**». Dos
     imprecisiones: la regla compara contra la **mediana** de promedios corridos,
     no contra el promedio; y "menos agresivo que ASHA" es una comparación sin
     sustento (Median Stopping evalúa en **cada** paso y poda ~50 %, ASHA poda a
     $1/\eta$ pero solo en los *rungs*; cuál poda más depende del espaciado).
  7. **p. 26, `prev_concepts.tex:329-331`** — «Cualquier proceso CUDA lanzado
     mientras el servidor está activo se convierte automáticamente en cliente».
     El servidor lo lanza el daemon de control **bajo demanda**, al conectarse el
     primer cliente, y la captura depende de que el proceso vea el
     `CUDA_MPS_PIPE_DIRECTORY` correspondiente. La redacción sugiere un servidor
     preexistente y una captura incondicional.
  8. **p. 26, `prev_concepts.tex:350`** — Hyper-Q se cita contra
     `cuda_programming_guide`. Hyper-Q se documenta en la guía de ajuste de Kepler
     y en la documentación de MPS; la guía de programación no usa ese nombre.
  9. **p. 29, `prev_concepts.tex:498-503`** — la Ecuación (3.1) no tiene límites en
     el sumatorio, no vincula $i$ con $[t_0,t_1]$, y $\Delta t_i$ («el intervalo
     entre muestras consecutivas») es ambiguo entre $t_i - t_{i-1}$ y $t_{i+1} -
     t_i$, que es lo que distingue la regla del rectángulo izquierdo de la
     derecha. La ecuación está numerada y nunca se referencia en el texto.
  10. **Definición de NVML enunciada de tres formas distintas**: «al menos un
      *kernel* estuvo activo en cualquier SM» (§3.1, p. 20), «al menos un **warp**
      activo» (`method.tex:145`), «al menos un *kernel* activo»
      (`experiments.tex:59`). La documentación de NVML la define en términos de
      *kernels*; la versión con *warp* es incorrecta. Como §3.1 es la sección que
      fija la definición, la unificación le corresponde. Falta además el **período
      de muestreo** de NVML para utilización, que es del orden de 1/6 s a 1 s
      según el producto — dato que condiciona la lectura de corridas cortas.
  11. **Redundancia**: el argumento ocupación-vs-utilización aparece tres veces
      casi textual (§3.1 p. 20, `method.tex:132-137`, `experiments.tex:58-70`).
      Debería quedar completo en §3.1 y referenciado después.
  12. **Género gramatical de "stream" inconsistente**: «en **una** stream»
      (`prev_concepts.tex:49`) vs «**un** stream distinto» (`:56`) y «**el**
      ambient stream» (`:55`).
  13. **`tesina.bib`**: `nnensembles` (Hansen & Salamon, *IEEE TPAMI* 12(10),
      1990) está declarado como `@inproceedings` con la revista en `booktitle`.
      Debería ser `@article` con `journal`.

### O23 — Ausencias estructurales: lo que el Capítulo 3 debía instalar y no instala

- **Gravedad**: mayor (acumulada)
- **Dónde**: pp. 20–29, capítulo completo
- **El problema**: además de autograd (O3) y precisión mixta (O4), faltan cuatro
  cosas que los Capítulos 4 y 5 usan sin base:
  1. **Jerarquía de memoria de la GPU.** §3.1 cubre SM, núcleos CUDA, SIMT y
     *warp*, y nada más: no hay registros, memoria compartida, L1/L2, ni memoria
     global con su ancho de banda. El Capítulo 5 sí usa la magnitud
     (`experiments.tex:13`: «320\,GB/s de ancho de banda de memoria»). La
     consecuencia es concreta: sin jerarquía de memoria, el capítulo no le da al
     lector el vocabulario para la **explicación alternativa principal** de los
     resultados —que los *jobs* concurrentes contienden por ancho de banda y por
     L2, no por SMs—, de modo que §3.9 puede afirmar sin contrapeso que la
     ganancia de la fusión «es de ocupación». Un jurado va a preguntar si los
     *kernels* de los modelos chicos estaban limitados por cómputo, por ancho de
     banda o por lanzamiento, y el marco conceptual del capítulo solo permite
     responder lo primero.
  2. **Modos de cómputo del dispositivo** (`default` / `exclusive process` /
     `prohibited`). `experiments.tex:36-38` los usa para diferenciar la
     configuración de MPS de la de Ray —una diferencia que el propio Capítulo 5
     reconoce que no aísla el efecto del orquestador—, y son un concepto del
     *driver* CUDA que correspondía a §3.1 o §3.7.
  3. **Límites de MPS**: número máximo de clientes por servidor (48 en Volta+),
     ausencia de particionado de VRAM entre clientes, y ausencia de
     preempción/QoS entre clientes de un mismo servidor. Los tres acotan
     directamente la pregunta central de la tesina ("cuántos entrenamientos
     entran en una GPU") y ninguno aparece.
  4. **Pérdida fusionada**: se nombra en `prev_concepts.tex:255` como una de las
     cuatro extensiones ablacionadas, antes de existir. Se define recién en
     `method.tex:873` y `appendix.tex:104`. Aceptable como referencia adelantada,
     pero es la única de las cuatro que no tiene ni una línea de definición en el
     capítulo de preliminares.
- **Qué haría falta**: dos párrafos en §3.1 (jerarquía de memoria + *roofline*
  cualitativo; modos de cómputo), tres líneas en §3.7 (límites de MPS), y una
  frase en §3.5 o §3.9 que diga qué es una pérdida fusionada antes de nombrarla.

## Preguntas de defensa

1. **Eficiencia energética.** §3.10 la define como *throughput* dividido energía,
   que da `samples·s⁻¹·J⁻¹`, y §4.7 como muestras dividido energía, que da
   `samples/J`. ¿Cuál calculó el código de `fugue`? Y si fue la primera, ¿cómo
   afecta eso al ordenamiento de estrategias en la Tabla de energía, dado que las
   corridas tienen duraciones muy distintas?

2. **Instrumento de energía.** ¿Cada cuántos milisegundos muestrea el hilo de
   fondo, y cuál es la ventana de promediado interna de la T4 para
   `nvmlDeviceGetPowerUsage`? ¿Se resta la potencia en reposo (~10–16 W en una
   placa de 70 W)? Y bajo MPS, donde la lectura es de placa y no por proceso, ¿en
   qué sentido se reporta "energía consumida" por *job* en las métricas de nivel
   individual de §4.7?

3. **Los 5 GB de ResNet-50.** ¿De dónde sale esa cifra? E04 y E11 corren cinco
   ResNet-50 concurrentes en una T4 de 16 GB. Si el número fuese correcto, no
   entrarían; si es de ImageNet 224×224 y sus experimentos son CIFAR 32×32, ¿por
   qué el desglose de §3.2 no incluye la resolución de entrada, que es el término
   dominante? Y en el mismo desglose: ¿cuánto ocupa el contexto CUDA por proceso
   en su T4, que es el número del que depende el argumento entero del Modelo
   Unificado?

4. **Ray como mecanismo de compartición.** Según §3.8, cada actor de Ray tiene su
   propio proceso y su propio contexto CUDA, y según §5.1 Ray corre sin MPS. Por
   el argumento de §3.1, entonces, los *jobs* de Ray se multiplexan temporalmente
   igual que la ejecución concurrente por defecto. ¿En qué sentido Ray es uno de
   "los tres mecanismos con que compartir una GPU" y no un orquestador que corre
   sobre el mecanismo por defecto? ¿Qué medición del Capítulo 5 distingue esas dos
   descripciones?

5. **`torch.compile`.** ¿Usó `mode="reduce-overhead"`? Sin eso no hay captura de
   CUDA Graphs, y §3.4 los presenta como habilitados por la compilación. ¿Cuántas
   recompilaciones registró Dynamo por corrida, y se superó el
   `cache_size_limit`? ¿Se limpiaba la caché en disco de Inductor entre las tres
   repeticiones, o la primera repetición pagó una compilación que las otras dos no?

6. **Ocupación.** §3.1 dice que `gpu_util` es la única observable de ocupación sin
   instrumentar el código, y §5.1 que medirla exigiría `ncu`/CUPTI, que serializan
   los lanzamientos. DCGM expone `DCGM_FI_PROF_SM_ACTIVE` y
   `DCGM_FI_PROF_SM_OCCUPANCY` a nivel de dispositivo, sin tocar la aplicación,
   con soporte desde Volta y por lo tanto en su T4. ¿Por qué no se usó? Con esa
   medición, la afirmación de §3.9 de que la ganancia de la fusión "es de
   ocupación" dejaría de ser un mecanismo postulado.

7. **HyperBand.** La regla del texto elimina $\lfloor (1-1/\eta)n \rfloor$ y
   Successive Halving conserva $\lfloor n/\eta \rfloor$; con $n=5,\eta=3$ difieren
   en un *trial*. ¿Cuál aplicó Ray Tune en E12–E15? Y en la misma línea: ¿qué
   algoritmo de búsqueda generó las configuraciones, y las distintas
   comparaciones entre planificadores partieron del mismo conjunto de
   configuraciones o de muestreos independientes?

---

# J04 — informe completo

# Capítulo 4, §§4.1–4.4 (pp. 31–37) — revisión

## Veredicto

El tramo describe bien *qué* hace cada estrategia y tiene momentos de honestidad
metodológica poco habituales en una tesina —la declaración del costo del tope de
SMs (p. 33) y la de que MPS y Ray corren bajo configuraciones distintas del
dispositivo (p. 36) son ejemplares—. Lo que lo frena es que esas declaraciones
sustituyen a la corrección: el capítulo reconoce tres sesgos que apuntan todos en
la misma dirección (contra MPS, contra Ray, a favor del Modelo Unificado) y no
mide ninguna celda de control que los acote. A eso se suman dos huecos que no
están declarados y que son más graves: el baseline secuencial nunca se
caracteriza como configuración —no se dice con cuántos *workers* ni con qué
*batch* corre, y sus propias cifras de utilización sugieren que está
sub-configurado— y la caché de compilación de `torch.compile` no se menciona en
ningún punto del documento, pese a que §4.2 se declara "el punto de referencia
para interpretar el costo de compilar". Con eso, el denominador de todos los
*speedups* del Capítulo 5 y el eje "compilado" quedan sin defensa.

## Fortalezas

- **La distinción de los dos modos de Ray está bien argumentada** (p. 34–35,
  `src/method.tex:269–291`). El argumento de por qué un planificador con poda es
  incorrecto en ensamble y CV —"eliminarían *jobs* válidos basándose en métricas
  intermedias que en ese contexto no tienen valor de selección"— es correcto y
  no es obvio; muchos trabajos comparan Ray con poda contra baselines sin poda
  sin notarlo. El Capítulo 5 (§5.3.2) lo sostiene después con datos.

- **El tratamiento de `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` es técnicamente
  correcto en lo que afirma** (p. 33, `src/method.tex:127–130`): que es un tope y
  no una reserva, y que la capacidad no usada por un cliente pequeño queda ociosa
  en lugar de redistribuirse, es exactamente el comportamiento documentado por
  NVIDIA. Que se establezca en el hijo antes de inicializar CUDA y que el uso de
  *spawn* garantice que no hereda estado CUDA del padre también es correcto.

- **La Figura 4.1 (p. 34) se lee sola** y justifica una decisión de diseño real
  —ventana deslizante frente a lote fijo— en lugar de ilustrar una obviedad. Es
  la figura mejor empleada del tramo.

- **La aclaración sobre qué mide NVML** (p. 33, `src/method.tex:144–150`) —métrica
  agregada a nivel de dispositivo, no atribuible por proceso— evita una lectura
  errónea que es frecuente y que el propio capítulo podría haber explotado.

## Objeciones

---

### 1. La caché de compilación de `torch.compile` no se declara, y §4.2 postula un mecanismo que es falso

- **Gravedad**: bloqueante
- **Dónde**: p. 32, `src/method.tex:61–71`
- **Cita**: "cada *job* compila su modelo al inicio de su entrenamiento y lo hace
  en solitario, de modo que el costo de *warm-up* se paga una vez por *job*, **se
  acumula linealmente** y no sufre contención de CPU ni de GPU con otras
  compilaciones en curso. Esto la convierte en el punto de referencia para
  interpretar el costo de compilar bajo las demás estrategias".

- **El problema**: la acumulación lineal no ocurre. En las cargas de ensamble y CV
  todos los *jobs* del grupo entrenan **el mismo modelo sobre el mismo dataset**
  (`src/prev_concepts.tex:214–215`), y el ejecutor secuencial los recorre **dentro
  de un mismo proceso** (así lo dice el propio documento en
  `src/experiments.tex:784–786`). En ese escenario, TorchDynamo cachea el artefacto
  compilado contra el *code object* del `forward` y sus *guards*; instanciar una
  segunda ResNet-18 con otra semilla no invalida ninguna guard de forma. El
  *warm-up* de los *jobs* 2..K en la ejecución secuencial es un *cache hit*, no una
  compilación. Además, la caché en disco de TorchInductor (FX graph cache, activa
  por omisión en las versiones que usa la campaña) se comparte **entre procesos y
  entre corridas**, de modo que MPS y Ray también reutilizan artefactos, y —lo que
  es peor— la segunda y la tercera repetición de cada combinación (§5.1: "cada
  combinación se ejecutó de forma independiente tres veces y se reporta la media")
  corren con caché tibia, y la primera estrategia de la campaña paga la caché fría
  por todas. Ni el orden de ejecución ni la política de caché se declaran en ningún
  punto del documento (`grep -i "cache\|inductor\|dynamo"` sobre `src/*.tex` no
  devuelve una sola mención del tema).

  Hay evidencia interna de que el mecanismo declarado es el equivocado: §5.6
  (`src/experiments.tex:1299–1300`) reporta puntos de equilibrio de 268 s (Modelo
  Unificado), **1008 s (secuencial)**, 1322 s (Ray) y 1325 s (MPS), y explica la
  separación diciendo que "en MPS y Ray cada trabajo vive en su propio proceso y
  compila su propio modelo, de modo que ese costo se paga $K$ veces"
  (`src/experiments.tex:1316–1317`). Si el secuencial también pagara $K$ veces, como
  afirma p. 32, su punto de equilibrio debería estar junto al de MPS y Ray y no un
  25 % por debajo. La cifra es consistente con reutilización intra-proceso; el
  texto la atribuye a otra cosa.

- **Qué haría falta**: (a) declarar explícitamente la política de caché —valor de
  `TORCHINDUCTOR_CACHE_DIR`, si se limpia entre corridas, entre estrategias y
  entre configuraciones de compilación—; (b) declarar el `mode`/`backend` de
  `torch.compile`, que hoy no aparece en ninguna parte del documento y que cambia
  el costo de *warm-up* en un orden de magnitud (`default` frente a
  `max-autotune`); (c) reescribir el párrafo de p. 32 para decir que el
  secuencial paga el *warm-up* **una vez por grafo distinto**, no una vez por
  *job*, y corregir en consecuencia la explicación de §5.6; (d) una celda de
  control sobre un experimento homogéneo (E01 basta) con caché en disco borrada
  antes de cada corrida, para acotar cuánto de la separación entre los cuatro
  puntos de equilibrio es caché y cuánto es estructura.

---

### 2. El baseline secuencial nunca se caracteriza como configuración, y sus propias cifras sugieren que está sub-optimizado

- **Gravedad**: bloqueante
- **Dónde**: p. 32, `src/method.tex:43–59`; contrastar con `src/method.tex:1213–1217`
  y `src/table_base_ensemble.tex:9–10`
- **Cita**: "Esta estrategia representa el comportamiento habitual de quien
  entrena múltiples modelos sin adoptar ningún mecanismo de compartición
  explícito: simplemente itera sobre la lista de *jobs* y llama al ciclo de
  entrenamiento para cada uno."

- **El problema**: toda la sección describe qué *no* hace el baseline y ninguna
  línea dice **con qué recursos corre**. En particular, no se dice cuántos
  *workers* de DataLoader usa. La pregunta no es retórica: el estimador
  (§4.6) selecciona $(k^*, w^*)$ maximizando primero $k$ y luego $w$, y para la
  ejecución secuencial $k=1$, de modo que —si el estimador se aplica— el
  secuencial debería recibir *todos* los núcleos disponibles; pero §4.1
  (`src/method.tex:28–29`) lista el número de *workers* como un parámetro **fijo
  del job**, lo que sugiere que el secuencial hereda el mismo $w$ recortado que
  usan las estrategias concurrentes para repartir la CPU entre $k^*$ procesos. Las
  dos lecturas son incompatibles y el documento no elige. Si vale la segunda, el
  baseline corre con una fracción de la CPU que tenía disponible y **todos los
  *speedups* del Capítulo 5 miden en parte paralelismo de carga de datos, no
  compartición de GPU**.

  Las cifras del propio banco apuntan en esa dirección. En E01 (ResNet-18 /
  CIFAR-10, T4) el baseline sin compilar rinde 207 s con **49.8 % de utilización
  de GPU**, y en E02 478 s con **50.3 %** (`src/table_base_ensemble.tex:9,17`). Una
  ResNet-18 sobre CIFAR-10 en una T4, con el DataLoader bien dimensionado, no
  debería dejar la mitad del acelerador ocioso: ese número es la firma de una
  ejecución limitada por la entrada. Que MPS suba a 74.8 % y Ray a 83.6 % sobre el
  mismo experimento es coherente con "varios procesos de carga en paralelo llenan
  el hueco que el baseline dejaba", que es un resultado mucho más modesto que "la
  concurrencia de *kernels* aprovecha SMs ociosos". El capítulo no distingue ambos
  mecanismos y §4.2 no da al lector con qué hacerlo.

  Agravante de reproducibilidad: la Tabla 5.1 (`src/experiments.tex:79–121`) define
  E01–E17 por modelo, dataset, tipo y $K$, y **no informa tamaño de *minibatch*,
  número de épocas ni número de *workers*** de ningún experimento. Con eso, ni
  siquiera es posible verificar externamente si el 49.8 % es esperable.

- **Qué haría falta**: (a) declarar en §4.2, en una frase, con cuántos *workers* y
  con qué *batch* corre cada *job* bajo la estrategia secuencial, y si el
  estimador se aplica con $k=1$; (b) si el baseline no recibe todos los núcleos,
  agregar una fila de control "secuencial con $w$ máximo" en al menos E01, E02 y
  E06, y recalcular los *speedups* contra ella —es el baseline justo—; (c)
  incorporar *batch*, épocas y $w$ a la Tabla 5.1.

---

### 3. El grado de concurrencia efectivamente alcanzado difiere entre estrategias por diseño y nunca se reporta

- **Gravedad**: bloqueante
- **Dónde**: p. 35, `src/method.tex:296–301`; contrastar con p. 32, `src/method.tex:91–95`
- **Cita**: "El estimador de paralelismo (§4.6) se ejecuta **en dos pasadas** para
  derivar estos valores: una primera pasada estima el límite de *jobs* paralelos
  **descontando el *overhead* del proceso coordinador de Ray**, y una segunda
  ajusta el número de *workers* del DataLoader por *job*".

- **El problema**: MPS obtiene $k^*$ del estimador sin descuento; Ray obtiene un
  $k$ derivado de un presupuesto de CPU y RAM ya recortado por su coordinador.
  Entonces, por construcción, **Ray puede correr con menos trabajos simultáneos
  que MPS en el mismo experimento**, y toda diferencia de tiempo entre ambos mezcla
  dos causas: el mecanismo de compartición y el grado de concurrencia. El
  documento registra la magnitud que resolvería la ambigüedad —§4.7 dice que el
  nivel de grupo incluye "el grado de concurrencia efectivamente alcanzado
  ($\mathit{max\_parallel}$ y número de *workers* del DataLoader)",
  `src/method.tex:1252–1254`— pero **ese valor no aparece en ninguna tabla ni
  figura del Capítulo 5**: `max_parallel` no tiene una sola ocurrencia en
  `src/experiments.tex`, y ninguna de las tablas (`src/table_base_ensemble.tex`,
  `src/table_summary_speedup.tex`, `src/table_hpo.tex`) lleva una columna de
  concurrencia. El lector no puede saber si el $1.56\times$ de MPS y el
  $1.50\times$ de Ray en ensamble se midieron con el mismo número de trabajos en
  vuelo.

  Hay además un riesgo concreto y verificable en la derivación de p. 35:
  `num_gpus = 1 / max_parallel`. Ray representa las cantidades de recurso en punto
  fijo con cuatro decimales; con $\mathit{max\_parallel}=15$ (E06), $1/15$ no es
  representable y el redondeo puede hacer que $15 \times \mathit{num\_gpus} > 1$,
  en cuyo caso el planificador coloca **14** actores y no 15. Si eso ocurrió, Ray
  corrió E06 con un trabajo menos que MPS y el capítulo lo atribuye a *overhead*
  del orquestador.

- **Qué haría falta**: una columna con el `max_parallel` y el $w$ efectivos por
  (experimento, estrategia) en las tablas base del Capítulo 5 —el dato ya está
  registrado, es cuestión de emitirlo— y una frase en §4.4 que declare cuánto
  descuenta la primera pasada para Ray. Si $k$ difiere entre MPS y Ray en algún
  experimento, la comparación de esa fila debe leerse con esa salvedad explícita.

---

### 4. MPS corre con un handicap auto-impuesto que el texto declara pero no acota con una sola medición

- **Gravedad**: mayor
- **Dónde**: p. 33, `src/method.tex:109–137`
- **Cita**: "Esta implementación fija en cambio un tope de $\lfloor 100/k^*
  \rfloor$ por ciento […] con tres clientes cada uno dispone del 33 % de los SMs,
  pero con los quince de E06 dispone apenas del 6 % […] **la configuración por
  defecto no se midió**, de modo que los resultados de MPS deben leerse como una
  cota inferior de lo que la estrategia podría alcanzar sin tope".

- **El problema**: la declaración es correcta y honesta, pero declarar un sesgo no
  lo elimina. MPS es uno de los dos competidores contra los que se mide la
  contribución propia de la tesina, y corre con una restricción que (i) el
  *default* de NVIDIA no impone, (ii) es un tope y no una reserva —el propio texto
  lo dice—, de modo que $\sum_i \lfloor 100/k^* \rfloor \le 100$ deja capacidad sin
  asignar por construcción (con $k^*=15$, $15\times 6=90\,\%$: un 10 % del
  dispositivo queda fuera del reparto), y (iii) se vuelve más restrictiva
  exactamente en los experimentos de alto $K$, que son los que el Capítulo 5 usa
  para mostrar que el Modelo Unificado escala mejor ($K^{0.54}$ contra $K^{0.12}$
  de MPS, `src/experiments.tex:359–360`). El sesgo no es aleatorio: crece con la
  variable respecto de la cual se afirma la ventaja.

  Detalle técnico adicional: NVIDIA redondea el porcentaje solicitado **hacia
  arriba** al siguiente límite de hilos soportado por el hardware, de modo que el
  6 % nominal sobre los 40 SMs de una T4 no equivale a 2.4 SMs sino al valor
  cuantizado inmediato superior. El texto razona sobre el porcentaje nominal como
  si fuera exacto.

  La justificación que se da —"hacer explícito y uniforme el nivel de
  concurrencia […] ningún cliente puede monopolizar los SMs y estirar el tiempo de
  completitud del grupo" (`src/method.tex:121–125`)— no se sostiene sin medición:
  bajo MPS el reparto por omisión ya es dinámico y sin tope ningún cliente
  "monopoliza" nada de forma persistente, porque los *kernels* de los demás
  coexisten en Hyper-Q. La decisión es defendible como diseño; lo que falta es la
  evidencia de que no cambia el orden de las estrategias.

- **Qué haría falta**: correr MPS **sin** `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` en
  tres experimentos elegidos por concurrencia creciente —E01 ($k^*$ chico), E06
  ($K=15$) y E12 (HPO)—, reportar el $\Delta$ de tiempo y energía, y decir si el
  ordenamiento del Capítulo 5 cambia. Son seis corridas adicionales.

---

### 5. Ray, MPS y el Modelo Unificado corren bajo modos de cómputo distintos y no hay ninguna celda cruzada

- **Gravedad**: mayor
- **Dónde**: p. 36, `src/method.tex:344–362`
- **Cita**: "Los experimentos con MPS levantan el daemon
  `nvidia-cuda-mps-server` y ponen la GPU en modo de cómputo *exclusive process*
  […] Los experimentos con Ray, en cambio, dejan la GPU en modo *default* y no
  emplean MPS […] **Ejecutar Ray sobre MPS es posible y queda como una variante no
  evaluada**."

- **El problema**: el párrafo es la mejor página del tramo en términos de
  honestidad y, a la vez, la que más daño le hace al Capítulo 5. Lo que se compara
  no es "orquestador A contra orquestador B" sino "MPS contra no-MPS", con el
  orquestador confundido dentro. El texto lo admite ("no aíslan el efecto del
  orquestador"), pero el Capítulo 5 después atribuye diferencias a mecanismos
  concretos del orquestador —"Ray supera a MPS en 10 de ellos **por la memoria
  adicional de sus actores**" (`src/experiments.tex:813–814`)— sin que el diseño
  permita separar esa causa de la del modo de cómputo. Y hay una consecuencia que
  el párrafo no menciona: el **Modelo Unificado también corre en modo *default* y
  sin MPS** (`src/experiments.tex:37–38`), es decir, es la única de las tres
  estrategias concurrentes que ni paga la multiplexación temporal de contextos (es
  un solo proceso) ni sufre el tope de SMs. Su ventaja se mide, en parte, contra
  dos competidores penalizados de maneras distintas.

- **Qué haría falta**: una celda de control "Ray sobre MPS" en al menos dos
  experimentos (uno de ensamble y uno de HPO). Con esa celda más la del punto 4,
  el diseño pasa de "dos combinaciones completas" a un factorial mínimo
  $\{\text{MPS}, \text{no MPS}\} \times \{\text{proceso}, \text{Ray}\}$ que sí
  aísla el orquestador. Alternativamente, si no se van a correr, la salvedad debe
  repetirse en cada afirmación causal del Capítulo 5, no solo acá.

---

### 6. El *overhead* que el capítulo señala como el límite definitorio de Ray nunca se mide

- **Gravedad**: mayor
- **Dónde**: p. 35–37, `src/method.tex:333–342` y `src/method.tex:446–454`
- **Cita**: "Este *overhead* puede representar **varios cientos de megabytes de
  RAM y algunos núcleos de CPU reservados**, que el estimador descuenta al
  calcular los recursos disponibles para los *jobs*." / "El límite es el
  *overhead*, y **es el más alto de las tres estrategias concurrentes**."

- **El problema**: "el más alto de las tres" es una afirmación cuantitativa y no
  hay ninguna medición que la sostenga en la dimensión que se invoca. El esquema
  de métricas de §4.7 (`src/method.tex:1239–1256`) **no incluye RAM del *host* ni
  utilización de CPU** en ninguna de sus dos granularidades; el Capítulo 5 mide
  VRAM, no RAM. La única evidencia disponible es indirecta (VRAM pico y tiempo), y
  no es la magnitud que el texto nombra. Además, "varios cientos de megabytes"
  reaparece en §3.8 como "entre 200 y 400 MB" (`src/prev_concepts.tex:415–416`) sin
  cita ni medición propia. El problema práctico es que ese número no observado
  entra en el estimador y recorta el $k$ de Ray (objeción 3): un descuento no
  medido produce un handicap no reportado que después se lee como resultado.

- **Qué haría falta**: instrumentar RSS del proceso coordinador de Ray y de los
  procesos hijos de MPS con `psutil` durante una corrida representativa de cada
  estrategia y reportar el número. Es una medición de minutos que convierte una
  afirmación en un dato, y además cierra el hueco del estimador.

---

### 7. Asimetría de implementación no declarada entre MPS y Ray: proceso nuevo por *job* frente a actor persistente con caché de *loaders*

- **Gravedad**: mayor
- **Dónde**: p. 32–33, `src/method.tex:91–99` y `src/method.tex:116–118`; p. 34–35,
  `src/method.tex:272–278`
- **Cita**: MPS — "cuando un proceso termina, el siguiente *job* en cola ocupa su
  *slot* de inmediato […] los procesos se crean mediante el método *spawn*". Ray —
  "cada actor es un proceso Ray independiente que ejecuta un *job* de entrenamiento
  completo, y el *pool* gestiona su ejecución en paralelo".

- **El problema**: leídas juntas, las dos descripciones implican que bajo MPS cada
  *job* paga arranque de intérprete Python, inicialización de CUDA, conexión al
  servidor MPS, construcción del DataLoader y *spawn* de sus *workers*, mientras
  que bajo Ray un actor persistente amortiza todo eso entre los *jobs* sucesivos
  que le toquen. El Capítulo 5 lo confirma de pasada, en una subordinada, cuatro
  secciones más adelante: "el ejecutor basado en Ray mantiene **una caché de
  *loaders* dentro de cada actor**" (`src/experiments.tex:443`). Esa es una ventaja
  de implementación otorgada a una estrategia y no a la otra, y no aparece en el
  capítulo donde se especifican las estrategias. En experimentos con muchos *jobs*
  cortos —E06 con $K=15$, E14 con $K=8$— la diferencia no es despreciable frente a
  los tiempos absolutos del banco.

- **Qué haría falta**: declarar la asimetría en §4.3/§4.4 con el costo por *job*
  que implica (basta con cronometrar *spawn* + init CUDA + construcción de loader
  en un proceso MPS y multiplicarlo por $K$), o eliminarla usando también un *pool*
  de procesos persistentes bajo MPS. Si se elimina, hay que rehacer las corridas
  de MPS; si se declara, hay que descontarla al comparar tiempos con Ray.

---

### 8. Contradicción interna sobre qué ocurre entre *jobs* en la ejecución secuencial

- **Gravedad**: menor
- **Dónde**: p. 32, `src/method.tex:51–53`
- **Cita**: "El tiempo total del grupo es la suma de los tiempos individuales, y
  el acelerador queda ocioso durante las transiciones entre *jobs* mientras el
  *framework* **libera y realoja recursos CUDA**."

- **El problema**: tres cosas, en dos renglones. (i) Si hay transiciones ociosas,
  el tiempo total **no** es la suma de los tiempos individuales, sino esa suma más
  las transiciones; la definición de $T_{\text{group}}$ de §4.7 ("desde el inicio
  del primer *job* hasta el fin del último", `src/method.tex:1250`) confirma que
  incluye las transiciones. (ii) "Libera y realoja recursos CUDA" contradice
  frontalmente lo que el Capítulo 5 afirma sobre el mismo ejecutor: "la reserva
  del *caching allocator* de PyTorch **se arrastra de un trabajo al siguiente**"
  (`src/experiments.tex:785–787`) —que es justamente lo contrario, y es lo que
  explica las tres anomalías de VRAM de E03—. (iii) Si además de arrastrarse la
  reserva hubiera una liberación explícita (un `empty_cache()` entre *jobs*), ese
  costo estaría inflando $T_{\text{seq}}$ y con él **todos** los *speedups*
  reportados, sin que el documento lo cuantifique.

- **Qué haría falta**: elegir una de las dos versiones, decir explícitamente si el
  ejecutor secuencial invoca `torch.cuda.empty_cache()` o equivalente entre
  *jobs*, y —si lo invoca— reportar cuánto pesa esa transición sobre
  $T_{\text{seq}}$ en el experimento más corto del banco.

---

### 9. "Límite inferior de rendimiento" es falso según los propios resultados

- **Gravedad**: menor
- **Dónde**: p. 32, `src/method.tex:55–57`
- **Cita**: "Su utilidad como *baseline* reside en que establece el **límite
  inferior de rendimiento** al que se comparan todas las estrategias
  concurrentes".

- **El problema**: no es un límite inferior, es un punto de referencia. El propio
  Capítulo 5 reporta múltiples celdas por debajo: el Modelo Unificado en E03 a
  $0.70\times$ (`src/experiments.tex:456–457`), el baseline compilado de E01 a
  $0.84\times$ y el de E02 a $0.94\times$ (`src/table_base_ensemble.tex:10,18`), y
  "tres por debajo del secuencial sin compilar" en `src/experiments.tex:489`. Un
  jurado que lea p. 32 y llegue a p. 45 encuentra una promesa incumplida en la
  primera página del capítulo.

- **Qué haría falta**: reemplazar por "punto de referencia" o "denominador común",
  y agregar la observación —que es un resultado, no una concesión— de que la
  concurrencia puede quedar por debajo del secuencial y que el capítulo siguiente
  identifica cuándo.

---

### 10. Bajo MPS no hay "cuota" de VRAM por cliente, y el mecanismo que la impondría no se menciona

- **Gravedad**: menor
- **Dónde**: p. 33, `src/method.tex:101–107`
- **Cita**: "la VRAM total disponible se divide entre los procesos activos, y un
  proceso que **excede su cuota** puede afectar a los demás. El factor de
  seguridad $\alpha$ del estimador reserva margen precisamente para absorber estas
  variaciones."

- **El problema**: por omisión MPS no impone ninguna cuota de memoria por cliente.
  Los clientes de Volta+ tienen espacios de direcciones virtuales separados —lo
  que el propio §3.7 dice correctamente (`src/prev_concepts.tex:354–356`)— pero
  compiten por el mismo pool físico sin partición; no existe una cuota que
  "exceder", solo un OOM que golpea al que asigne último. El mecanismo que sí
  impone un límite por cliente es `CUDA_MPS_PINNED_DEVICE_MEM_LIMIT`, que el
  documento no menciona ni usa —lo cual es una decisión legítima, pero entonces el
  vocabulario de "cuota" es incorrecto—. Nota de reproducibilidad conexa: **$\alpha$
  no tiene valor numérico en ningún punto del documento** (aparece en
  `src/method.tex:106`, `:1199` y `:1200`, siempre como símbolo), de modo que la
  restricción de VRAM del estimador no es reproducible.

- **Qué haría falta**: reformular en términos de "pool compartido sin partición";
  mencionar `CUDA_MPS_PINNED_DEVICE_MEM_LIMIT` como la alternativa no adoptada y
  por qué; y dar el valor de $\alpha$ en §4.6.

---

### 11. La afirmación sobre aislamiento de fallos bajo MPS es más fuerte de lo que el propio §3.7 sostiene

- **Gravedad**: menor
- **Dónde**: p. 34, `src/method.tex:165–167`
- **Cita**: "Además, MPS **no ofrece aislamiento de fallos entre clientes**: un
  error en un proceso puede afectar al resto de los procesos activos bajo el mismo
  servidor."

- **El problema**: en Volta y posteriores —incluida la T4 de la campaña— MPS sí
  provee contención de fallos: un error de un cliente (acceso ilegal, OOM) termina
  a ese cliente sin arrastrar a los demás. Lo que sigue propagándose son los fallos
  irrecuperables del dispositivo. El propio documento lo dice con la precisión
  correcta cuatro capítulos antes: "un error **hardware irrecuperable** en un
  cliente (page fault no manejable, error ECC fatal) pone al servidor MPS en estado
  de fallo" (`src/prev_concepts.tex:364–367`). §4.3 generaliza esa frase acotada a
  "un error en un proceso".

- **Qué haría falta**: alinear p. 34 con §3.7, restringiendo la afirmación a
  fallos irrecuperables del dispositivo.

---

### 12. Faltan parámetros de instrumentación necesarios para reproducir §4.3

- **Gravedad**: menor
- **Dónde**: p. 33, `src/method.tex:139–150`
- **Cita**: "La monitorización de GPU durante la ejecución concurrente se realiza
  desde el proceso coordinador mediante un hilo de fondo que muestrea la interfaz
  NVML **a intervalos regulares**."

- **El problema**: el intervalo no se da acá, ni en §3.10 —que basa la energía en
  $E=\sum_i P_i\,\Delta t_i$ y advierte que "la frecuencia de muestreo determina la
  precisión de la estimación" sin decir cuál se usó, `src/prev_concepts.tex:503–506`—
  ni en §5.1. La energía es una de las cinco métricas primarias del trabajo y su
  instrumento no es reproducible. Falta además, para reproducir MPS: los comandos y
  el orden de arranque del daemon (`nvidia-cuda-mps-control -d`,
  `nvidia-smi -c EXCLUSIVE_PROCESS`), el directorio de *pipes*
  (`CUDA_MPS_PIPE_DIRECTORY`) y si el servidor se reinicia entre repeticiones. La
  redacción "durante la ejecución concurrente" deja además abierto si el baseline
  secuencial se instrumenta con el mismo hilo muestreador o por otra vía: si el
  instrumento difiere entre estrategias, las comparaciones de energía y utilización
  no son homogéneas.

- **Qué haría falta**: un párrafo de instrumentación en §4.3 (o en §5.1) con el
  período de muestreo en ms, la secuencia exacta de arranque de MPS y una frase que
  confirme que las cuatro estrategias se miden con el mismo hilo y el mismo
  período.

---

### 13. §4.1 promete una ortogonalidad que el propio capítulo desmiente, y una métrica por *job* que §4.3 declara imposible

- **Gravedad**: menor
- **Dónde**: p. 31, `src/method.tex:15–17` y `src/method.tex:30–36`
- **Cita**: "Ambas dimensiones son intercambiables: **cualquier** tipo de carga
  puede combinarse con **cualquier** estrategia de ejecución." / "el ciclo de
  entrenamiento registra […] **utilización de GPU —media y máxima—**".

- **El problema**: (i) la ortogonalidad se rompe tres páginas después: "usar el
  planificador de Ray Tune en cargas de ensamble o CV **sería incorrecto**"
  (`src/method.tex:288–289`), y la carga multi-modelo solo se usa en la ablación
  del Modelo Unificado (`src/method.tex:21–24`). La propiedad real es "cualquier
  carga corre bajo cualquier estrategia, con una restricción sobre qué planificador
  admite cada carga"; conviene decirla así desde el principio. (ii) §4.1 anuncia
  utilización de GPU al cierre de cada *job*, y §4.3 explica que bajo MPS eso no es
  atribuible por proceso (`src/method.tex:144–150`). §4.7 lo resuelve
  (`src/method.tex:1254–1256`), pero el lector se cruza la contradicción cinco
  páginas antes de la aclaración.

- **Qué haría falta**: matizar la frase de ortogonalidad en p. 31 y mover a §4.1
  la salvedad de que la utilización y la VRAM solo son interpretables a nivel de
  grupo bajo las estrategias multiproceso.

---

### 14. El capítulo no separa qué es contribución propia y qué es configuración de herramientas existentes

- **Gravedad**: menor
- **Dónde**: todo el tramo; en particular p. 31, `src/method.tex:8–17`, y p. 36,
  `src/method.tex:436–444`
- **Cita**: "la ventaja de Ray no reside en el mecanismo de compartición sino en
  lo que aporta alrededor: […] las estrategias de poda que Ray Tune trae
  incorporadas […] **Ninguna de las otras tres estrategias evaluadas ofrece un
  equivalente**."

- **El problema**: el capítulo describe cuatro estrategias sin decir en ningún
  momento qué línea divide lo aportado por la tesina de lo que es configurar
  software existente. Un jurado necesita saberlo para valorar el trabajo: por lo
  que se lee, §4.2 es un bucle `for`, §4.3 es un *pool* de procesos más una
  variable de entorno, §4.4 es una configuración de Ray Tune, y la contribución
  real de ingeniería está en el estimador (§4.6) y en el Modelo Unificado (§4.5) —
  que son las dos secciones que el capítulo no destaca como tales. La frase citada
  agrava el punto en la otra dirección: "ninguna de las otras tres ofrece un
  equivalente" presenta como propiedad de las *estrategias* lo que es una decisión
  de *esta implementación* —la poda es ortogonal al mecanismo de compartición, y el
  propio trabajo futuro propone agregarla al Modelo Unificado
  (`src/publications.tex:16–18`)—. §5.3.2 (`src/experiments.tex:567–576`) discute
  esto correctamente; §4.4 debería anticiparlo en lugar de afirmar lo contrario.
  Falta además, en un capítulo que se llama "framework desarrollado", un puntero al
  artefacto: el repositorio existe y está declarado en `src/publications.tex:9`,
  pero §4 no lo cita ni da un *commit*.

- **Qué haría falta**: un párrafo de cierre en §4.1 que enumere explícitamente qué
  se implementó (el *framework*, el estimador, los cuatro ejecutores, el Modelo
  Unificado) frente a qué se configuró (MPS, Ray Tune, sus planificadores), con la
  referencia al repositorio y al *commit* de la campaña; y reformular la frase de
  p. 36 como "ninguna de las otras tres, tal como se implementaron en este trabajo,
  ofrece un equivalente".

---

**Nota sobre una objeción que no hago.** El riesgo de que el *speedup* de Ray en
HPO sea poda y no concurrencia está tratado —y bien— fuera de mi tramo: §5.3.2
(`src/experiments.tex:534–579`) aísla FIFO frente a ASHA dentro del propio Ray,
y §5.7 y §5.8 restringen las comparaciones de calidad a FIFO. §4.4 sí debería
anticiparlo con una remisión, pero el problema no está sin resolver.

## Preguntas de defensa

1. En E01 el baseline secuencial rinde 207 s con 49.8 % de utilización de GPU.
   ¿Con cuántos *workers* de DataLoader y con qué tamaño de *minibatch* corrió esa
   fila? Si el estimador se aplica al secuencial con $k=1$, debería haberle
   asignado todos los núcleos disponibles; ¿lo hizo? Y si no lo hizo: ¿qué queda
   del $1.43\times$ de MPS cuando el baseline recibe la CPU completa?

2. Los cuatro puntos de equilibrio de compilación son 268 s, 1008 s, 1322 s y
   1325 s, y §5.6 los explica diciendo que "en MPS y Ray el costo se paga $K$
   veces". Si el secuencial también lo pagara $K$ veces, ¿por qué su punto de
   equilibrio está un 25 % por debajo del de MPS y Ray? ¿Se limpió
   `TORCHINDUCTOR_CACHE_DIR` entre corridas, entre estrategias y entre las tres
   repeticiones de cada combinación, y en qué orden se ejecutó la campaña?

3. El estimador corre en dos pasadas para Ray, descontando el *overhead* del
   coordinador, y en una sola para MPS. ¿Cuál fue el `max_parallel` efectivo de
   cada estrategia en E02, E06 y E12? Si Ray corrió con menos trabajos simultáneos
   que MPS, ¿cómo se separa el *overhead* del orquestador del menor grado de
   concurrencia en las diferencias de tiempo que el Capítulo 5 le atribuye?

4. Usted declara que los resultados de MPS son una cota inferior porque el tope de
   $\lfloor 100/k^*\rfloor$ % no se comparó contra el *default*, y que el Modelo
   Unificado escala como $K^{0.54}$ contra $K^{0.12}$ de MPS. Como el tope se
   estrecha justamente al crecer $K$ —6 % por cliente en E06—, ¿cuánto de esa
   diferencia de exponentes puede explicar el tope? ¿Qué costaría medir E01, E06 y
   E12 sin él?

5. "El límite es el *overhead* [de Ray], y es el más alto de las tres estrategias
   concurrentes." El esquema de métricas de §4.7 no registra RAM del *host* ni
   utilización de CPU. ¿Sobre qué medición se apoya esa afirmación, y cuántos MB y
   cuántos núcleos le descontó efectivamente el estimador a Ray en cada
   experimento?

6. El ejecutor de Ray mantiene una caché de *loaders* dentro de cada actor
   persistente; el de MPS crea un proceso nuevo por *job* vía *spawn*. ¿Cuánto
   cuesta por *job* ese arranque bajo MPS —intérprete, init de CUDA, conexión al
   servidor, construcción del DataLoader— y qué fracción de la diferencia de
   tiempo entre MPS y Ray en E06 y E14 se explica por esa asimetría de
   implementación y no por el mecanismo de compartición?

---

# J05 — informe completo

# Capítulo 4, §§4.5–4.7 (Modelo Unificado, estimación de paralelismo, métricas) — revisión

Tramo revisado: pp. 37–48 del PDF; `src/method.tex:458–1283`. Se consultó el
Apéndice A (`src/appendix.tex`) solo para verificar si el cuerpo se apoya en él
correctamente, y los capítulos 3 y 5 para no objetar cosas que están definidas
en otro lado.

## Veredicto

La sección es la mejor escrita del capítulo y en varios puntos ---el
tratamiento de BatchNorm bajo `vmap`, la separación entre mecanismo de diseño y
extensión ablacionable, la declaración anticipada de que la pérdida fusionada no
rinde--- exhibe un rigor superior al que se espera de una tesina de grado. Lo
que la frena son tres cosas de distinta naturaleza: (a) el cuerpo afirma la
equivalencia con el entrenamiento aislado en términos más fuertes de los que el
Apéndice A demuestra, y en un caso ---los estadísticos acumulados de
normalización de un sub-modelo congelado--- en términos que la propia mecánica
descrita contradice; (b) la rama *compile*, que es la mitad de la contribución,
descansa sobre una captura de CUDA Graphs cuyo prerrequisito de configuración el
documento nunca declara; y (c) §4.6 y §4.7 son las dos secciones más flojas del
capítulo: la primera presenta una heurística sin parametrizar ni validar con el
vocabulario de un modelo, y la segunda define métricas de nivel de *job* que
bajo las tres estrategias concurrentes no son atribuibles, cosa que el §5.1 dice
y el §4.7 no.

## Fortalezas

- **El tratamiento de BatchNorm bajo `vmap` (pp. 41–42)** es el pasaje más
  fuerte del capítulo. Identifica un modo de falla real, silencioso y visible
  solo en evaluación posterior; descarta la solución obvia (castear los
  *buffers*) con el argumento correcto (el casteo materializa una copia y la
  actualización se pierde); y cierra con una afirmación honesta y precisa
  ---«la función **no se vuelve pura** [...] la impureza no desaparece: se
  vuelve auditable»--- en lugar de reclamar más de lo que consiguió. Es el tipo
  de párrafo que distingue a alguien que implementó de alguien que leyó.

- **La distinción entre mecanismo de diseño y extensión ablacionable** (máscara
  de época vs. las cuatro extensiones, p. 38–39) está bien planteada y evita la
  confusión habitual de ablacionar cosas que no se pueden desactivar.

- **Anticipar el resultado negativo** de la pérdida fusionada en la propia
  sección de diseño (p. 43–44: «Conviene adelantar que ese ahorro no se
  materializa») en lugar de esconderlo en el capítulo de resultados.

- **La condición restrictiva de los *streams*** declarada de entrada (p. 42:
  «Ese "cuando" es restrictivo [...] De los seis experimentos de la ablación esa
  condición se cumple en uno») es exactamente la autolimitación que un jurado
  quiere leer antes de ver los números.

- **La Tabla 4.1 con las dos filas marcadas $(\star)$** declara las dos
  regresiones respecto del trabajo original en lugar de omitirlas. También es
  correcta y bien argumentada la discusión de p. 44 sobre cuáles de las cuatro
  extensiones habrían servido al *paper* original y cuáles no.

- Los tres diagramas (4.3, 4.4, 4.5) se leen solos y la Figura 4.5 lleva en el
  epígrafe la salvedad de que es esquemática y no una medición.

---

## Objeciones

### 1. «Convergencia idéntica a la aislada» — el cuerpo afirma lo que el Apéndice A niega

- **Gravedad**: bloqueante
- **Dónde**: p. 45, `src/method.tex:1084`
- **Cita**: «Esto garantiza que la convergencia de cada sub-modelo sea idéntica
  a la que tendría entrenado de forma aislada, preservando la validez de los
  resultados de entrenamiento.»
- **El problema**: el Apéndice A dice explícitamente lo contrario en tres de las
  seis filas de su propia Tabla A.1. El orden de *minibatches* con *loader*
  compartido es igual **solo en distribución** (Obs. A.1); la aleatoriedad en
  GPU bajo entrelazado es igual **solo en distribución** (Obs. A.2); y las
  muestras consumidas por época **no son iguales** (Prop. A.4). A eso hay que
  sumar lo que el propio §5.7 mide: `vmap` altera el orden de las reducciones en
  punto flotante y el Modelo Unificado se aparta del $R^2$ exacto en 0,08
  puntos en E05/E06, los únicos experimentos donde el instrumento tiene
  resolución para verlo. La palabra que corresponde no es «idéntica» sino «igual
  en distribución, y exacta en el gradiente condicionado al mismo *minibatch*».
  El mismo problema, más leve, está en `method.tex:773` («El gradiente que
  recibe cada sub-modelo es entonces exactamente el que tendría entrenando
  aislado»): es exacto **dado el mismo lote**, y con *loader* compartido ese
  lote no es el que el trabajo aislado habría sorteado. La frase de la p. 45 es
  la que un jurado lee como la afirmación portante sobre validez de resultados,
  y está mal.
- **Qué haría falta**: reescribir la oración de `method.tex:1084` acotando el
  alcance («la trayectoria del optimizador de cada sub-modelo es la del
  entrenamiento aislado sobre la misma secuencia de lotes; el Apéndice A precisa
  qué se preserva exactamente y qué solo en distribución») y añadir en
  `method.tex:773` el condicional «dado el mismo *minibatch*». No es un problema
  de redacción: tal como está, la oración certifica algo que el propio documento
  refuta 60 páginas más adelante.

### 2. Nada congela los estadísticos acumulados de normalización de un sub-modelo terminado

- **Gravedad**: bloqueante
- **Dónde**: pp. 39, 42 y 46; `src/method.tex:596`, `:824–831` (ecs. 4.3–4.4),
  Tabla 4.1 fila «Sub-modelos terminados»
- **Cita**: p. 39: «la máscara $m_i = 0$ anula su contribución a la pérdida del
  *bucket* [...] y su tasa de aprendizaje se congela, mientras el sub-modelo
  sigue consumiendo lotes para que la forma del tensor despachado no cambie.»
  Tabla 4.1: «La máscara $m_i{=}0$ anula la contribución al *loss* y congela los
  pesos (lr = 0)».
- **El problema**: el diseño mantiene deliberadamente el *forward* del
  sub-modelo terminado, y las ecs. (4.3)–(4.4) aplican la actualización de
  momento sobre los *buffers* reales **en cada paso y sin depender de $m_i$ ni
  de $\eta_i$**. Los estadísticos acumulados no son parámetros: no los toca el
  optimizador, de modo que ni la máscara ni $\eta_i = 0$ los detienen. Un
  sub-modelo «congelado» sigue absorbiendo las estadísticas por lote de todas
  las épocas restantes del *bucket*, y eso cambia sus predicciones en modo
  evaluación, que es exactamente el único momento en que esos *buffers* se leen
  ---el modo de falla que la propia p. 41 describe para la vía del casteo. Afecta
  a tres de los cinco modelos que alcanzan la ruta vectorizada (los que llevan
  BatchNorm). El Apéndice A agrava el problema en lugar de cubrirlo: su
  Tabla A.1 clasifica «Congelamiento de sub-modelos terminados» bajo
  *Exactamente igual* y la Prop. A.5 enumera cuatro familias de **optimizador**,
  con verificación empírica «en los cuatro casos que distingue», sin mencionar
  el único estado mutable que el propio apéndice había identificado en el
  *forward*. Es decir: el cuerpo se apoya en un resultado del apéndice que no
  cubre el caso.
- **Qué haría falta**: o bien el código ya enmascara la actualización de los
  *buffers* por fila $i$ ---y entonces hay que decirlo en `method.tex:596` y
  añadirlo a la Prop. A.5---, o bien no lo hace y hay que corregirlo y
  reclasificar la fila correspondiente de la Tabla A.1. En cualquiera de los dos
  casos, la verificación directa que el apéndice ya realiza sobre las cuatro
  familias de optimizador debe extenderse a un modelo con BatchNorm: entrenar un
  *bucket* con presupuestos de época mixtos y comprobar que
  `running_mean`/`running_var` del sub-modelo terminado quedan bit a bit iguales
  a los del entrenamiento aislado. En los experimentos publicados la máscara
  nunca se activa, de modo que ningún número depende de esto; pero el mecanismo
  se presenta como correcto y verificado, y como está descrito no lo es.

### 3. La rama *compile* depende de un modo de `torch.compile` que el documento nunca declara

- **Gravedad**: mayor
- **Dónde**: pp. 42–43, `src/method.tex:945–950`; también §3.4
  (`src/prev_concepts.tex:172–184`)
- **Cita**: «Se aplica `torch.compile` sobre el *forward* de cada *bucket*, lo
  que permite a TorchInductor emitir el grafo como un CUDA Graph y pasar a modo
  *graph replay* a partir del segundo paso».
- **El problema**: `torch.compile` en su configuración por omisión **no** captura
  CUDA Graphs. La captura requiere `mode="reduce-overhead"` (o, equivalentemente,
  `torch._inductor.config.triton.cudagraphs=True`). Busqué el modo en las tres
  fuentes donde debería estar ---§3.4, §4.5 y §5.1--- y no aparece en ninguna;
  la cadena `reduce-overhead` no figura en ningún `.tex`. Esto no es un detalle
  de configuración: todo el andamiaje conceptual de la sección cuelga de ahí. La
  razón de ser de la máscara de época («si el grupo se encogiera [...] el grafo
  se invalidaría», p. 39), la exclusión mutua entre *streams* y *compile*
  (p. 43), el requisito de `drop_last=True` (§3.4) y la lectura del 2.25× de E15
  en la ablación presuponen todos que hay un CUDA Graph capturado. Si el modo es
  el de omisión, no lo hay, y la sección justifica con un mecanismo un
  comportamiento producido por otro (la reducción de *overhead* de *dispatch* de
  Inductor, que es real pero distinta).
- **Qué haría falta**: declarar el modo exacto de `torch.compile` en §4.5 y en la
  configuración experimental de §5.1, y aportar la evidencia de que la captura
  efectivamente ocurre ---un contador de `torch._inductor`, un log de
  `cudagraph_trees`, o una traza que muestre el colapso de lanzamientos a partir
  de la segunda iteración. Sin eso, la afirmación de *graph replay* no está
  sostenida y la rama *compile* no es reproducible.

### 4. El estimador de paralelismo se declara transversal pero no se aplica al Modelo Unificado

- **Gravedad**: mayor
- **Dónde**: p. 47, `src/method.tex:1188`; contraste con `:92–99` (MPS) y
  `:311–318` (Ray); ausencia en todo §4.5
- **Cita**: «Un componente transversal al *framework* es el estimador de
  paralelismo, que determina cuántos *jobs* pueden ejecutarse simultáneamente sin
  que el sistema colapse por exceso de demanda de VRAM o de núcleos de CPU.»
- **El problema**: para MPS el estimador fija un *pool* de exactamente $k^*$
  ranuras con ventana deslizante y además tapa cada cliente en
  $\lfloor 100/k^*\rfloor$ % de SMs (`method.tex:92–125`); para Ray
  retro-calcula `num_gpus = 1/max_parallel` (`:311–318`). §4.5 no menciona el
  estimador ni una sola vez: los $K$ *jobs* van a *buckets* por clave de
  homogeneidad y **todos** corren a la vez («combina los $K$ modelos del grupo
  en un único contexto CUDA», `:465`). Se siguen dos consecuencias. Primera, de
  comparabilidad: si el Modelo Unificado corre a concurrencia $K$ y MPS/Ray a
  $k^*$, la comparación entre estrategias confunde el ejecutor con el nivel de
  concurrencia, y ni §4.7 ni el capítulo 5 reportan un solo valor de $k^*$
  aunque §4.7 declare `max_parallel` como métrica registrada de grupo
  (`:1253`). Segunda, de diseño: el Modelo Unificado carece del control de
  admisión que el estimador provee a las otras dos, que es precisamente el
  riesgo que la misma sección declara en p. 45 («la necesidad de mantener todos
  los pesos en memoria simultáneamente puede superar la VRAM disponible [...]
  impidiendo la ejecución»). El documento describe el peligro y omite decir que
  la única salvaguarda del *framework* no está conectada a esa estrategia.
- **Qué haría falta**: decir explícitamente en §4.5 si el Modelo Unificado
  consulta $k^*$ y qué hace si $K > k^*$ (¿parte el grupo en tandas de $k^*$
  *buckets*? ¿lo ignora?), y reportar en §5.1 la tabla de $k^*$ y $w^*$ efectivos
  por experimento y estrategia. Sin eso, la afirmación de que las cuatro
  estrategias reciben «el mismo trabajo» (§5.3) no se puede auditar.

### 5. El Apéndice A prueba la alineación de índices para un caso que no es el del cuerpo

- **Gravedad**: mayor
- **Dónde**: p. 41 (`src/method.tex:779–781`), ec. 4.1 (`:594`), Fig. 4.6
  (`:1004`); contraste con `src/appendix.tex:206–216` (Prop. A.3)
- **Cita**: cuerpo, p. 41: «[el Apéndice A] incluye la justificación de dos
  decisiones que de él se desprenden: sumar las pérdidas en lugar de
  promediarlas, y el orden en que se aparean predicciones y etiquetas al aplanar
  el tensor apilado». Apéndice, Prop. A.3: «Si $y \in \mathbb{R}^{B}$ es la
  etiqueta **compartida**, el vector `y.repeat(K)` tiene en la posición
  $r = iB+j$ el valor $y_j$».
- **El problema**: la proposición demuestra la alineación bajo el supuesto de
  etiqueta compartida entre los $K$ sub-modelos. Pero el cuerpo escribe la
  pérdida con etiquetas por sub-modelo ---ec. 4.1: $\mathcal{L}_i(\hat Y_i, y_i)$;
  Fig. 4.6: $y \in \mathbb{R}^{K\times BS}$--- y el *loader* compartido se aplica
  solo «cuando sus configuraciones de *split* coinciden» (p. 44,
  `method.tex:1056`). En los cinco experimentos de validación cruzada
  (E07–E11) los pliegues tienen particiones de entrenamiento distintas: los lotes
  y las etiquetas son necesariamente por sub-modelo, y `y.repeat(K)` no es lo que
  corresponde. La Observación que sigue a la Prop. A.3 advierte que el error
  alternativo (`repeat_interleave`) produce «un entrenamiento silenciosamente
  incorrecto», lo que hace más grave que el caso $y \in \mathbb{R}^{K\times B}$
  ---el de un tercio del banco--- quede sin cubrir. El cuerpo delega en el
  apéndice una garantía que el apéndice da para otro caso.
- **Qué haría falta**: extender la Prop. A.3 al caso de etiquetas apiladas
  ($y$ de forma $(K,B)$ aplanado *row-major*, que es el caso trivialmente
  correcto) y decir en §4.5 cuál de las dos rutas toma cada tipo de carga.
  Adicionalmente, §4.5 debería declarar que en validación cruzada el DataLoader
  **no** se comparte, porque hoy eso se lee solo en una subordinada de p. 44 y
  cambia el análisis de recursos de esa misma página.

### 6. «Un único *kernel* batched» y «un único dispatch Python» son falsos, y el propio texto los contradice

- **Gravedad**: mayor
- **Dónde**: p. 39, `src/method.tex:628` y `:638`; epígrafe de la Fig. 4.4
  (`:733`); contraste con p. 41, `:792–793`
- **Cita**: «los parámetros de los $K$ sub-modelos se apilan y el *forward pass*
  se despacha en un único *kernel* batched» (`:628`); «El resultado es un único
  dispatch Python que produce $\hat{Y}$» (`:638`); epígrafe Fig. 4.4: «esta
  implementación despacha un único *kernel* batched de tamaño $K$ mediante
  `vmap`».
- **El problema**: `vmap` no fusiona el *forward* en un *kernel*. Sustituye cada
  operación por su regla de *batching*, de modo que un *forward* de ResNet-18
  sigue emitiendo decenas de *kernels*: lo que se reduce es el factor $K$ en el
  número de *dispatches* **por operación**, no el número de operaciones. La
  propia tesina lo dice bien ciento cincuenta líneas más adelante ---«no hay bucle, sino un
  re-despacho operación por operación» (`:792`)--- y toda la explicación de
  cuándo `vmap` rinde (`:653`: «proporcional al *overhead* de dispatching Python
  relativo al tiempo de cómputo del *kernel*») presupone la lectura correcta. Es
  la página que introduce el mecanismo central de la contribución y la
  formulación que ahí se fija es la equivocada; también es la que se propaga al
  epígrafe de la figura y a la fila «*Forward* multi-modelo» de la Tabla 4.1
  («1 dispatch»).
- **Qué haría falta**: reemplazar «un único *kernel* batched» por «un único
  *dispatch* por operación en lugar de $K$» en `:628`, `:638`, en el epígrafe de
  la Fig. 4.4 y en la Tabla 4.1. La ec. (4.2) y el diagrama pueden quedar como
  están; lo que hay que corregir es la prosa.

### 7. El escalado dinámico de la pérdida (AMP) acopla a los sub-modelos y no está en el inventario

- **Gravedad**: mayor
- **Dónde**: p. 40 (`src/method.tex:738–748`, precisión mixta) y pp. 40–41
  (`:766–781`, «Por qué fusionar no acopla a los sub-modelos»)
- **Cita**: «escala la pérdida antes del *backward* para que los gradientes
  pequeños no se hundan bajo el mínimo representable»; y, dos párrafos después,
  «si los $K$ modelos comparten un tensor de parámetros, una única pérdida y un
  único paso de optimización, ¿no se influyen entre sí? La respuesta es que no».
- **El problema**: el argumento de no-acoplamiento es algebraico y es correcto en
  su dominio, pero omite un canal de acoplamiento que la propia sección acaba de
  introducir. El escalado de pérdida de AMP es estado global dinámico: la escala
  se comparte entre los $K$ sub-modelos y se reduce cuando **cualquiera** de
  ellos produce gradientes no finitos, con salto de paso asociado. En
  entrenamiento aislado cada trabajo tendría su propia trayectoria de escala.
  No es un caso de borde: la precisión mixta está activa en trece de los quince
  experimentos por decisión explícita (p. 40). La palabra `GradScaler` no
  aparece en ningún `.tex`, ni en §4.5 ni en el inventario de la Tabla A.1 de
  lo que la fusión preserva y lo que no.
- **Qué haría falta**: agregar una fila al inventario del Apéndice A y una
  oración a §4.5 que diga si hay un escalador por *bucket* o uno por sub-modelo,
  y en el primer caso reconocer el acoplamiento (y acotarlo: si en la campaña no
  hubo desbordes, decirlo, que es un dato que el *framework* puede registrar).

### 8. §4.6 presenta como modelo lo que es una heurística sin parametrizar ni validar

- **Gravedad**: mayor
- **Dónde**: p. 47, `src/method.tex:1188–1230`
- **Cita**: «El estimador modela tres restricciones independientes»; «donde
  $\alpha < 1$ es un factor de seguridad que reserva margen para el *overhead*
  del runtime CUDA»; «selecciona la configuración $(k^*, w^*)$ que maximiza
  primero el número de *jobs* paralelos y luego el número de *workers*,
  formalizando el compromiso entre paralelismo de modelos y paralelismo de
  datos».
- **El problema**: son cinco defectos acumulados en dos páginas.
  (i) **$\alpha$ no tiene valor.** Es el parámetro que decide cuántos trabajos
  entran y no se dice cuánto vale, ni cómo se eligió, ni qué sensibilidad tiene
  el resultado a su elección. Sin él, §4.6 no es reproducible.
  (ii) **La tercera restricción no tiene fórmula.** Las restricciones 1 y 2 se
  dan como expresiones cerradas; la de RAM se enuncia en prosa («no debe superar
  la memoria del sistema disponible») sin decir cómo se estima la RAM que
  requiere un DataLoader con $w$ *workers*. Como el mínimo de las tres es el
  resultado, una de las tres queda sin definir.
  (iii) **No son independientes.** $w$ entra en la restricción 2 y en la 3, y el
  óptimo se busca conjuntamente sobre $(k,w)$; llamarlas «independientes» y
  después optimizar conjuntamente es contradictorio.
  (iv) **El objetivo lexicográfico se asume, no se justifica.** «Maximizar
  primero el número de *jobs* paralelos» presupone que más concurrencia es mejor,
  que es exactamente la pregunta que el capítulo 5 investiga y responde con
  matices (§5.9: `vmap` con $K=3$ *cuesta* un 10 % en E01). Llamarlo
  «formalizar el compromiso» es un abuso: no hay compromiso formalizado, hay una
  prioridad fijada por decreto.
  (v) **El perfil de VRAM se mide en un régimen y se aplica en otro.** El perfil
  se obtiene «entrenando cada combinación con el *batch* size máximo» y en
  solitario, de modo que incluye un contexto CUDA por trabajo. Bajo el Modelo
  Unificado el contexto se paga una sola vez y bajo MPS los clientes comparten
  recursos de *scheduling*, con lo que $k^*\cdot V_{\text{job}}$ sobreestima
  sistemáticamente la memoria en las dos estrategias donde más importa; y en las
  búsquedas de hiperparámetros que barren el tamaño de *minibatch* (E12–E15) se
  reserva para el *batch* mayor también en las configuraciones chicas.
  El capítulo 6 (`conclusions.tex:201–214`) reconoce que el estimador «ignora la
  contención de los recursos internos de la GPU» y propone contrastarlo con un
  techo empírico como trabajo futuro, lo cual es correcto; pero §4.6 no lleva
  ninguna de esas salvedades y se lee como si el mecanismo estuviera validado.
- **Qué haría falta**: dar el valor de $\alpha$ y la fórmula de la restricción 3;
  cambiar «restricciones independientes» por «restricciones acopladas por $w$»;
  presentar el criterio $(k^*,w^*)$ como la política heurística que es y decir
  por qué se eligió esa prioridad; y trasladar a §4.6 la salvedad que hoy está
  solo en el capítulo 6. Un barrido de $k$ sobre un solo experimento, mostrando
  dónde cae la rodilla del *throughput* frente al $k^*$ predicho, convertiría la
  sección de asertiva en sostenida y cabría en media página.

### 9. §4.7 define métricas de nivel de *job* que bajo concurrencia no son atribuibles, y §5.1 lo contradice

- **Gravedad**: mayor
- **Dónde**: p. 47, `src/method.tex:1239–1246` y p. 48, `:1250–1256`;
  contraste con `src/experiments.tex:58–70`
- **Cita**: §4.7: «Para cada *job* se registra: tiempo total de entrenamiento
  ($T_{\text{job}}$), muestras procesadas, *throughput* individual (samples/s),
  utilización media y máxima de GPU, pico de VRAM en MB, energía consumida (J)».
  §5.1: «por eso se reporta como magnitud del grupo en las tres estrategias
  concurrentes y no se descompone por trabajo».
- **El problema**: NVML entrega potencia, utilización y memoria a nivel de
  **dispositivo**. Bajo el Modelo Unificado, además, un único proceso posee un
  único *pool* del *allocator* para los $K$ sub-modelos, de modo que «pico de
  VRAM del *job*» no tiene definición operativa; lo mismo la energía y la
  utilización por *job*. §4.7 acota esto solo para MPS y solo para las métricas
  de grupo («bajo MPS la utilización y la memoria se atribuyen al proceso
  servidor»), dejando la lista de nivel de *job* sin ninguna salvedad, mientras
  que §5.1 dice que no se descompone por trabajo en ninguna de las tres
  estrategias concurrentes. Las dos secciones no pueden ser ciertas a la vez.
  Hay además un descuido de redacción en `:1254`: «Las tres últimas solo son
  interpretables a nivel de grupo» incluye al grado de concurrencia, que es una
  magnitud de grupo por definición y no necesita esa aclaración.
- **Qué haría falta**: en §4.7, marcar explícitamente qué métricas de nivel de
  *job* son válidas bajo qué estrategias (tiempo, muestras, épocas, *accuracy* y
  pérdida: todas; VRAM, energía y utilización: solo bajo el *baseline*
  secuencial), y remitir a §5.1 en lugar de contradecirla.

### 10. $T_{\text{group}}$ no está definido de forma no ambigua, y es la métrica principal

- **Gravedad**: mayor
- **Dónde**: p. 48, `src/method.tex:1249–1251` y `:1259–1261`
- **Cita**: «tiempo de completitud del grupo ($T_{\text{group}}$, desde el inicio
  del primer *job* hasta el fin del último)».
- **El problema**: «el inicio del primer *job*» significa cosas distintas en cada
  estrategia y el documento no fija cuál. ¿Entra la creación de los procesos con
  *spawn* y la inicialización de sus contextos CUDA (MPS)? ¿El levantamiento del
  daemon `nvidia-cuda-mps-server` y el cambio de modo de cómputo del
  dispositivo? ¿La inicialización del clúster de Ray y el registro de actores?
  ¿La construcción de los *buckets*, el apilado de parámetros y la primera
  captura del grafo (Modelo Unificado)? De §4.4 (`:331–333`) se deduce que el
  *warm-up* de compilación sí entra; del resto no se dice nada. La ventaja
  principal que §4.5 reclama para el Modelo Unificado es exactamente «la
  eliminación del *overhead* de inicialización por proceso que tienen MPS y Ray»
  (p. 45, `:1097–1099`): dónde arranca el cronómetro **es** la cantidad en
  disputa, y queda sin definir.
- **Qué haría falta**: definir $T_{\text{group}}$ con los eventos exactos que lo
  delimitan (por ejemplo: desde que el ejecutor recibe la lista de *jobs* hasta
  que el último devuelve, incluyendo toda la puesta en marcha propia de la
  estrategia y excluyendo la descarga de *datasets*), y decir si el arranque del
  daemon MPS y del clúster de Ray están dentro o fuera. Media docena de líneas.

### 11. «Las cuatro estrategias procesan exactamente las mismas muestras» es falso según el propio Apéndice A

- **Gravedad**: mayor
- **Dónde**: p. 48, `src/method.tex:1279–1281`; contraste con
  `src/appendix.tex:359–370` (Prop. A.4) y `src/prev_concepts.tex:182–184`
- **Cita**: «En los demás las cuatro estrategias procesan exactamente las mismas
  muestras, de modo que es el inverso del tiempo y no agrega nada».
- **El problema**: la Prop. A.4 establece que la ruta vectorizada descarta el
  último *minibatch* incompleto y consume $\lfloor N/B\rfloor B$ muestras en
  lugar de $N$, y la clasifica bajo «No igual, con cota». §3.4, por su parte,
  dice que «en la práctica se usa `drop_last=True` en el DataLoader», en un
  párrafo genérico sobre CUDA Graphs que no distingue estrategias. El lector
  obtiene tres lecturas incompatibles y no puede saber cuáles ejecutores
  descartan el último lote. Importa porque la eficiencia energética
  ---una de las cinco métricas primarias--- tiene «muestras procesadas» en el
  numerador: si una estrategia procesa menos muestras, su ventaja en
  muestras/J está mal atribuida, aunque la magnitud esté acotada por
  $(B-1)/N \le 0{,}25\,\%$ en E01.
- **Qué haría falta**: decir en §4.7 qué estrategias usan `drop_last=True` y,
  si no todas, o bien uniformarlo o bien reportar las muestras efectivamente
  procesadas por estrategia (el *framework* ya las registra: figuran en la lista
  de nivel de *job* de `:1240`).

### 12. El ahorro de trabajo del DataLoader compartido es un mecanismo alternativo que el documento no separa

- **Gravedad**: mayor
- **Dónde**: p. 44–45, `src/method.tex:1055–1062`
- **Cita**: «un único DataLoader alimenta a todos los sub-modelos del *bucket*.
  La reducción en el uso de CPU y RAM del sistema es proporcional a $K$,
  aliviando una de las principales fuentes de presión de recursos en cargas con
  muchos *jobs* pequeños.»
- **El problema**: compartir el *loader* no solo ahorra procesos: hace que el
  Modelo Unificado ejecute **una** vez la decodificación y el aumento de datos
  que las otras tres estrategias ejecutan $K$ veces. Es decir, no reparte mejor
  el mismo trabajo de anfitrión: hace $1/K$ de ese trabajo. Y la propia §4.6
  declara que la CPU y la RAM son restricciones vinculantes del sistema, con lo
  que la hipótesis de que parte del *speedup* del Modelo Unificado proviene de
  ahí ---y no de la fusión del contexto CUDA, que es el mecanismo que §4.5
  postula (`:1095–1099`)--- es plausible y no está descartada. La afirmación de
  proporcionalidad en $K$, además, se enuncia sin medición alguna. Nótese que la
  ablación no puede distinguirlas: el *loader* compartido está clasificado como
  «pieza que no es extensión» y por lo tanto activo en las seis configuraciones,
  incluida la *Baseline*.
- **Qué haría falta**: o bien medir la variante con $K$ *loaders* independientes
  en al menos un experimento con aumento de datos costoso (basta un punto para
  acotar el efecto), o bien declarar explícitamente en §4.5 que el *loader*
  compartido es una fuente de ventaja distinta de la fusión del contexto y que la
  campaña no las separa. Hoy la sección postula un mecanismo y describe otro sin
  advertir que compiten.

### 13. Dos citas no sostienen lo que se les atribuye

- **Gravedad**: menor
- **Dónde**: p. 42, `src/method.tex:858`; p. 43, `src/method.tex:968`
- **Cita**: «Esta extensión asigna un *ambient stream* propio~\cite{pytorch\_compile}
  a cada *bucket*»; «La incompatibilidad proviene de PyTorch~\cite{cuda\_graphs},
  no de esta implementación: `torch.compile` no desactiva los *streams* al
  capturar el grafo».
- **El problema**: `pytorch_compile` es la página de documentación de
  `torch.compiler` (`tesina.bib`), que no dice nada sobre *streams* CUDA
  ambientes; la referencia correcta es `torch.cuda.stream` / *CUDA semantics*.
  Y `cuda_graphs` es la *CUDA C++ Programming Guide* de NVIDIA: un documento de
  NVIDIA sobre la API de C no puede establecer una afirmación sobre qué hace o
  deja de hacer `torch.compile` al capturar. La afirmación además no es
  autoevidente ---los *cudagraph trees* de Inductor sí manejan *streams* laterales
  durante la captura en algunos caminos---, de modo que es justamente la que
  necesita una referencia que la sostenga.
- **Qué haría falta**: reemplazar ambas citas por referencias de PyTorch que
  digan lo que se afirma (documentación de `torch.cuda.Stream` para la primera;
  para la segunda, la sección de *CUDA Graph Trees* de la documentación de
  `torch.compile` o un *issue* del repositorio), o convertir la segunda en una
  observación empírica propia y decir cómo se comprobó.

### 14. Colisiones de notación entre ecuaciones vecinas y con el Apéndice A

- **Gravedad**: menor
- **Dónde**: ecs. (4.1) `:594`, (4.2) `:631` y (4.3)–(4.4) `:826–830`;
  Figs. 4.4 y 4.6
- **Cita**: ec. (4.1): «$\mathcal{L} = \sum_{i=1}^{K} m_i \cdot
  \mathcal{L}_i(\hat{Y}_i, y_i)$»; ec. (4.3): «`running_mean` $\leftarrow$
  $(1-m)$ `running_mean` $+\, m\,\hat\mu$».
- **El problema**: $m$ es la máscara de época en (4.1) y el momento de BatchNorm
  en (4.3)–(4.4), a tres páginas de distancia y sin advertencia. Y $B$ es el
  tensor de *buffers* en la ec. (4.2) y en la Fig. 4.4 ---donde además nunca se
  define en el texto: el lector debe inferirlo--- mientras que $B$ es el tamaño
  de *minibatch* en todo el Apéndice A y $\mathit{BS}$ en el cuerpo. Un lector
  que vaya del cuerpo al apéndice, que es el recorrido que el propio texto le
  pide en p. 41, encuentra el mismo símbolo con dos significados.
- **Qué haría falta**: renombrar el momento de BatchNorm a $\rho$ o
  $\mathit{mom}$; definir $B$ en el texto que precede a la ec. (4.2) o
  renombrarlo a $\mathcal{B}$; y unificar el símbolo del tamaño de *minibatch*
  entre cuerpo y apéndice.

### 15. El *paper* de referencia es un preprint y sus números se citan de forma ambigua

- **Gravedad**: menor
- **Dónde**: p. 38, `src/method.tex:505–508`
- **Cita**: «El *paper* reporta reducciones de VRAM de hasta un 53 % frente a
  PyTorch secuencial, y *speedups* de hasta un 81 % para modelos pequeños con
  *scheduling* de prioridad sobre una NVIDIA RTX 4090».
- **El problema**: (a) «*speedup* de hasta un 81 %» es ambiguo ---¿$1{,}81\times$
  o una reducción del 81 % del tiempo?--- y el resto de la tesina reporta sus
  propios *speedups* en múltiplos ($1{,}47\times$, $2{,}25\times$), de modo que
  el lector no puede comparar la cifra del *paper* con las propias, que es
  justamente para lo que está ahí. (b) Según `tesina.bib`, UnifiedNN es un
  preprint de arXiv (2408.01331) sin revisión por pares; el capítulo lo llama
  «el *paper*» a lo largo de diez páginas y construye sobre él la contribución
  central sin declarar ese estatus en ningún momento. No es una objeción al uso
  de la fuente ---es legítima--- sino a no declararlo.
- **Qué haría falta**: expresar ambas cifras en la misma unidad que las propias y
  decir una vez que se trata de un preprint.

### 16. La descripción de la precisión mixta mezcla dos mecanismos distintos

- **Gravedad**: menor
- **Dónde**: p. 40, `src/method.tex:740–748`
- **Cita**: «El entrenamiento en *precisión mixta* ejecuta las operaciones
  dominantes [...] en media precisión, mientras conserva en 32 bits una copia
  maestra de los pesos y el estado del optimizador».
- **El problema**: esa es la descripción del esquema de Micikevicius et al., que
  efectivamente mantiene una copia maestra en FP32 de pesos que viven en FP16.
  El AMP de PyTorch ---que es lo que la implementación usa, y lo sugiere la cita
  al blog de PyTorch dos líneas después--- no tiene copia maestra: los parámetros
  **son** FP32 y `torch.autocast` castea por operación. El párrafo funde los dos
  mecanismos en uno. Menor, pero está en la sección que después razona en detalle
  sobre en qué dtype quedan los *buffers* de normalización, donde la distinción
  importa.
- **Qué haría falta**: separar la descripción del esquema general (Micikevicius)
  de la de su realización en PyTorch (`autocast` + `GradScaler`), y decir cuál se
  usa.

### 17. Dos afirmaciones circulares o autoevidentes presentadas como hallazgos

- **Gravedad**: menor
- **Dónde**: p. 44, `src/method.tex:1046–1049`; p. 46, `:1170–1178`
- **Cita**: «la ablación del Capítulo 5 lo confirma: sobre la carga heterogénea
  E17 [...] los *streams* por *bucket* rinden un *speedup* de $1.47\times$ [...]
  mientras que `vmap` no aporta mejora alguna»; y «en las cargas homogéneas
  naturalmente paralelizables que abarca esta tesina, los sub-modelos terminan
  aproximadamente al mismo tiempo y la diferencia de VRAM pico respecto de la
  implementación original es marginal».
- **El problema**: (a) en E16/E17 los *buckets* son unitarios y `vmap` **no se
  ejecuta** ---la propia p. 40 lo dice: «$K{=}1$, con lo cual no hay nada que
  vectorizar y la implementación recae en el dispatch *eager* original». Que no
  aporte mejora no es un resultado que la ablación confirme, es una identidad; el
  $1{,}01\times$ de la Tabla 5.10 es ruido entre corridas. Verifiqué el
  $1{,}47\times$ y el 33 % de energía contra `src/table_ablation.tex` y
  `experiments.tex:1584–1588`: ambos son correctos. (b) «marginal» se afirma sin
  medición, y el caso donde no es marginal ---E17, donde XLM-RoBERTa retiene
  $\approx 4{,}6$ de los $\approx 13{,}9$ GB durante la segunda mitad de la
  corrida--- está bien tratado en `experiments.tex:207–232` pero §4.5 no lo
  referencia, de modo que en la p. 46 el asunto parece saldado y no lo está.
- **Qué haría falta**: (a) reformular como «`vmap` no aplica, por construcción»;
  (b) añadir en p. 46 la remisión a §5.2, que ya hizo el trabajo.

### 18. La gestión de optimizadores queda descrita de forma ambigua y reintroduce el costo que `vmap` elimina

- **Gravedad**: menor
- **Dónde**: p. 45, `src/method.tex:1080–1086`
- **Cita**: «Cada sub-modelo mantiene su propio optimizador con su tasa de
  aprendizaje y configuración independiente. Al finalizar el paso de *backward*
  [...] se llama al paso del optimizador de cada sub-modelo **activo**.»
- **El problema**: dos cosas. (i) «activo» sugiere que los sub-modelos terminados
  no reciben paso de optimizador, mientras que la p. 39 y la Prop. A.5 del
  apéndice insisten en que el mecanismo es $\eta_i = 0$ ---que solo tiene sentido
  si el paso **sí** se ejecuta. El lector no puede saber cuál de las dos cosas
  hace el código, y de eso depende que la Prop. A.5 sea pertinente o superflua.
  (ii) $K$ pasos de optimizador por iteración reintroducen en el paso de
  actualización exactamente el *overhead* de *dispatch* multiplicado por $K$ que
  `vmap` elimina en el *forward*; con parámetros ya apilados en tensores $(K,d)$,
  un único paso fusionado (`foreach`/`fused`) sobre el tensor apilado es la
  quinta extensión natural y ni se implementa ni se discute por qué no. Tampoco
  se explica cómo obtienen su gradiente $K$ optimizadores independientes cuando
  autograd lo deposita sobre el tensor apilado, que es un detalle no trivial de
  la implementación y el tipo de cosa que un jurado pregunta.
- **Qué haría falta**: precisar si los terminados reciben paso con $\eta = 0$ o
  no lo reciben; y agregar un párrafo sobre por qué el paso de optimización no se
  fusiona, aunque la respuesta sea «heterogeneidad de hiperparámetros dentro del
  *bucket*» (que es una buena respuesta: las tasas de aprendizaje difieren por
  diseño).

### 19. No se declara cómo se maneja la aleatoriedad bajo `vmap`

- **Gravedad**: menor
- **Dónde**: pp. 39–42, §4.5 completa; contraste con `src/appendix.tex:348–356`
  (Obs. A.2)
- **Cita**: Apéndice, Obs. A.2: «Cada máscara sigue siendo Bernoulli($p$) e
  **independiente**, por lo que tampoco aquí se altera la distribución
  marginal».
- **El problema**: `torch.func.vmap` exige declarar explícitamente el argumento
  `randomness`; por omisión (`'error'`) las operaciones aleatorias dentro de la
  función transformada fallan, y con `'same'` los $K$ sub-modelos reciben la
  **misma** máscara de *dropout*, que es precisamente la independencia que la
  Obs. A.2 afirma. El documento no menciona el argumento en ninguna parte, y
  tampoco especifica las implementaciones de los modelos del registro, de modo
  que el lector no puede saber si alguno de los cinco que atraviesan la ruta
  vectorizada lleva *dropout* (MobileNetV3-Small, presente en E07, E09 y E15, lo
  lleva en su clasificador en la implementación estándar de torchvision). Si lo
  lleva y el modo es `'same'`, se agrega una tercera fuente de correlación
  intra-*bucket* a las dos que el apéndice ya declara, con el mismo efecto sobre
  la diversidad de un ensamble que la Obs. A.1 razona para el orden de lotes.
- **Qué haría falta**: declarar en §4.5 el valor de `randomness` usado y, si es
  `'different'`, decirlo explícitamente al lado de la Obs. A.2, que hoy afirma la
  independencia sin justificarla.

---

## Preguntas de defensa

1. **Sobre los *buffers* de normalización.** Cuando un sub-modelo agota su
   presupuesto de épocas y $m_i = 0$, el diseño mantiene su *forward* corriendo
   a propósito y las ecs. (4.3)–(4.4) actualizan `running_mean` y `running_var`
   sin depender de $m_i$ ni de $\eta_i$. ¿Dónde se enmascara esa actualización?
   Y si no se enmascara: ¿en qué sentido el sub-modelo está congelado, y cómo se
   sostiene la fila «Congelamiento de sub-modelos terminados — exactamente
   igual» de la Tabla A.1 para los tres modelos con BatchNorm?

2. **Sobre la rama *compile*.** ¿Con qué modo se invoca `torch.compile`? Si es
   el de omisión, TorchInductor no captura CUDA Graphs, y entonces la
   justificación de la máscara de época, la exclusión mutua con los *streams* y
   el requisito de `drop_last=True` estarían explicando un mecanismo que no está
   activo. ¿Qué evidencia hay de que la captura ocurre ---un contador, un log de
   `cudagraph_trees`, una traza?

3. **Sobre la concurrencia comparada.** ¿A qué $k^*$ corrió cada estrategia en
   cada experimento? Si MPS mantiene un *pool* de $k^*$ ranuras con tope de
   $\lfloor 100/k^*\rfloor$ % de SMs y Ray declara `num_gpus = 1/max_parallel`
   mientras el Modelo Unificado fusiona los $K$ trabajos sin consultar al
   estimador, ¿por qué la comparación mide el ejecutor y no el nivel de
   concurrencia?

4. **Sobre la alineación en validación cruzada.** En los cinco experimentos de
   CV los pliegues no comparten *loader* ni etiquetas, de modo que $y$ tiene
   forma $(K,B)$ y no es el caso que demuestra la Prop. A.3. ¿Qué hace el código
   en esa ruta, y qué descarta que sea el error de `repeat_interleave` que el
   propio apéndice describe como silenciosamente incorrecto ---dado que no
   cambia ninguna forma de tensor y no dispara ninguna excepción?

5. **Sobre AMP y la fusión.** Con precisión mixta la escala de pérdida es estado
   dinámico compartido. Si los gradientes de un sub-modelo desbordan, ¿de quién
   se saltea el paso y a quién se le baja la escala? ¿Cómo se concilia eso con
   «el gradiente que recibe cada sub-modelo es exactamente el que tendría
   entrenando aislado»?

6. **Sobre la atribución del *speedup*.** Con el DataLoader compartido, el
   Modelo Unificado ejecuta una vez el aumento y la decodificación que las otras
   tres estrategias ejecutan $K$ veces, y §4.6 declara que la CPU es una
   restricción vinculante. ¿Qué parte de la ventaja medida es fusión del
   contexto CUDA y qué parte es trabajo de anfitrión que sencillamente no se
   hizo? ¿Hay alguna corrida con $K$ *loaders* independientes que las separe?

---

# J06 — informe completo

# Capítulo 5, §5.1–§5.3 (pp. 50–63) — revisión

## Veredicto

El tramo está bien escrito y tiene una disciplina de divulgación de límites que
está por encima del promedio de una tesina: reconoce que MPS vs. Ray no aísla el
orquestador, que la utilización NVML no ordena estrategias, que el par
tamaño-de-modelo/dataset queda confundido, y que la ablación con $n=2$ no
distingue diferencias chicas. Los números por experimento reproducen sin
excepción desde las tablas: verifiqué las tres parejas de ensamble, el liderazgo
del Modelo Unificado en los cinco compilados de CV y todos los rangos de HPO, y
todos dan. Lo que frena al tramo son tres cosas que sí comprometen lo que viene
después. Primero, el capítulo compara estrategias que difieren en más de una
variable y no publica cuáles: la concurrencia efectiva $k^*$, el número de
*workers* $w^*$ y el tope de SMs por cliente MPS quedan fijados por un estimador
descrito en el Capítulo 4 y no aparecen en ningún lado del Capítulo 5. Segundo,
no hay dispersión en ninguna tabla, y el texto ordena estrategias con márgenes
de 0.2 % a 1 %. Tercero, los tres agregados de §5.3 —la Tabla 5.2, la Figura 5.1
y la ley $K^{0.54}$— usan denominadores, selecciones de planificador y ajustes
que no están documentados, y los tres cambian de conclusión cuando se los
reconstruye desde las tablas del propio capítulo.

## Fortalezas

- **La divulgación de límites es real y no cosmética.** §5.1 p. 50
  (`experiments.tex:39`) dice que MPS vs. Ray "no aísla el efecto del
  orquestador"; §5.1 p. 51 (`:58-68`) explica qué mide y qué no mide la
  utilización NVML y se niega a usarla para ordenar; §5.2 p. 53 (`:154-158`)
  admite que en tres de los cuatro contrastes de tamaño cambia también el
  *dataset*; §5.2 pp. 53-54 (`:205-232`) detalla la omisión del *Model
  Separator* y argumenta en qué dirección sesga cada mitad. Ese registro es
  poco frecuente y hay que decirlo.
- **Las tres parejas de ensamble son un diseño de una sola variable, bien
  construido.** E03/E04, E01/E02 y E05/E06 comparten modelo, *dataset* y tipo de
  carga y sólo mueven $K$, una por clase de tamaño. Es la parte más limpia del
  banco y el capítulo la usa correctamente.
- **La convención de $T_{\text{base}}$ de las tablas es la correcta y está
  explícita.** El pie de las Tablas 5.3–5.5 fija el secuencial *sin* compilar
  como denominador en las dos filas, de modo que un número mayor siempre es
  menos tiempo. Eso hace comparables la columna compilada y la no compilada de
  cada estrategia, que es lo que la §5.8 necesita.
- **§5.3.2 pp. 63 (`:565-583`) separa bien dos preguntas** —"qué herramienta
  conviene" y "si la concurrencia degrada el entrenamiento"— y restringe Ray a
  FIFO para la segunda. El razonamiento es correcto y anticipa la objeción
  obvia.
- **Existe artefacto público** con las 504 corridas crudas y el código que
  genera figuras y tablas (`publications.tex:9`). §5.1 debería remitir a él.

## Objeciones

### 1. La concurrencia efectiva y la configuración del DataLoader nunca se reportan, y no son las mismas entre estrategias

- **Gravedad**: bloqueante
- **Dónde**: p. 50, `src/experiments.tex:11-43` (§5.1, "Hardware", "Modo de
  cómputo del dispositivo"); el mecanismo omitido está en
  `src/method.tex:1188-1231` y `src/method.tex:91-99`.
- **Cita**: «Cada estrategia se ejecuta bajo la configuración de GPU que le
  corresponde: MPS con el daemon `nvidia-cuda-mps-server` activo y la GPU en
  modo *exclusive process*; Ray y el Modelo Unificado en modo *default* y sin
  MPS.» (p. 50)
- **El problema**: eso no es la configuración del experimento, es una fracción
  de ella. El Capítulo 4 establece que un estimador de paralelismo elige, por
  experimento, el par $(k^*, w^*)$ como
  $k^*=\min(\text{VRAM}, \lfloor C_{\text{disp}}/w \rfloor, \text{RAM})$,
  "maximizando primero el número de *jobs* paralelos y luego el número de
  *workers*" (`method.tex:1214-1217`), y que MPS "mantiene un *pool* de
  exactamente $k^*$ *slots* activos" con ventana deslizante
  (`method.tex:94-95`). De ahí se sigue que cuando $K > k^*$ **MPS y Ray no
  ejecutan los $K$ trabajos a la vez, los sirven en tandas**, mientras que el
  Modelo Unificado fusiona los $K$ en un grafo por construcción. El capítulo no
  informa: cuántos vCPU y cuánta RAM tiene cada instancia, qué $w^*$ se usó, ni
  cuál fue $k^*$ en ningún experimento. Consecuencias concretas: (a) el eje
  horizontal de la Figura 5.2 (p. 57) está rotulado "Jobs del grupo ($K$)" y
  §5.2 lo define como "la cantidad $K$ de trabajos que se lanzan juntos"
  (`:138-139`), pero para MPS y Ray es el tamaño de la cola, no la concurrencia;
  en el extremo E06 ($K=15$) puede estar comparando 15-way real contra $k^*$-way;
  (b) el mecanismo que §5.3.1 postula para explicar la ventaja del Modelo
  Unificado —"un solo DataLoader" contra $K$ copias del *batch*, `:435-445`— se
  dirime exactamente en $w$ y en los núcleos disponibles, que son los dos
  números que faltan; (c) al no fijarse $k^*$ ni $w$, las estrategias difieren
  en al menos dos variables además del mecanismo de compartición.
- **Qué haría falta**: agregar a §5.1 las especificaciones del host (vCPU, RAM
  del sistema) y una tabla con $(k^*, w^*)$ efectivos por experimento y
  estrategia. Si en algún experimento $k^* < K$, decirlo y excluir ese punto de
  la regresión de la Figura 5.2 o rotular el eje con la concurrencia real. Sin
  esos números el capítulo no es reproducible y la Figura 5.2 no mide lo que su
  eje dice.

### 2. Ninguna tabla reporta dispersión, y el texto ordena estrategias con márgenes de 0.2 %–1 %

- **Gravedad**: bloqueante
- **Dónde**: p. 51, `src/experiments.tex:50-56`; Tablas 5.3–5.5 (pp. 59, 60, 62);
  Figuras 5.3–5.5 (pp. 58, 63).
- **Cita**: «Cada combinación se ejecutó de forma independiente tres veces y se
  reporta la media. El estudio de ablación […] se ejecutó con dos corridas por
  configuración […] y eso condiciona lo que puede afirmarse: con $n=2$ las
  diferencias de pocos puntos porcentuales no se distinguen de la variabilidad
  entre corridas.» (p. 51)
- **El problema**: el párrafo enuncia el criterio correcto y después lo aplica
  sólo a la campaña que *no* sostiene el capítulo. Con $n=3$ y sin desvío,
  rango ni intervalo publicado, el lector no puede aplicar ese mismo criterio a
  las Tablas 5.3–5.5, y el texto sí saca conclusiones de diferencias menores a
  las que declaró indistinguibles: la Tabla 5.3 resalta como "de menor tiempo"
  la fila **compilada** de MPS en E04 (1021 s) sobre la no compilada (1023 s),
  una diferencia del **0.2 %**; la Tabla 5.5 resalta ASHA en E14 (260 s) sobre
  HB (261 s), **0.4 %**; y la afirmación «sin compilar, MPS lidera los cinco
  experimentos» de §5.3.1 (`:472-473`) descansa en E09 sobre 285 s de MPS contra
  288 s de Ray, **1 %**. Las Figuras 5.3–5.5 sí llevan barras de error, pero
  ningún epígrafe dice qué representan (¿desvío? ¿rango? ¿error estándar?), de
  modo que tampoco se pueden usar. Agrava el cuadro que §5.2 p. 53
  (`:166-176`) invoque el vocabulario del factorial cruzado —"permite estimar
  los dos efectos principales […] y también su *interacción*"— y cite a
  Gelman–Stern y a Nieuwenhuis sobre el error de comparar significaciones, sin
  que en todo el tramo se realice ninguna prueba inferencial ni se publique un
  solo estadístico de dispersión.
- **Qué haría falta**: agregar a las Tablas 5.3–5.5 el desvío (o el rango) de
  las tres repeticiones en la columna de tiempo, decir en los epígrafes de las
  Figuras 5.3–5.5 qué son las barras, y no resaltar ni afirmar liderazgo cuando
  la diferencia cae dentro de esa dispersión. En E04 y E14 lo honesto es marcar
  empate.

### 3. El denominador del *speedup* cambia dentro de §5.3 sin que el texto lo señale

- **Gravedad**: mayor
- **Dónde**: p. 56, `src/experiments.tex:334-337` y epígrafe de la Figura 5.1
  (`:342-344`), contra el pie de las Tablas 5.3–5.5.
- **Cita**: «Los cocientes van siempre contra el *baseline* secuencial y nunca
  contra la mejor estrategia» (p. 56, `:335-336`) — y el epígrafe: «respecto del
  *baseline* secuencial **de su misma configuración**» (p. 56, `:343-344`).
- **El problema**: son dos denominadores distintos en la misma página. Las
  Tablas 5.3–5.5 y las Figuras 5.2–5.5 dividen por el secuencial **sin
  compilar** en las dos filas; la Figura 5.1 divide por el secuencial **de la
  misma configuración de compilación**. Lo verifiqué numéricamente: los seis
  recuentos del texto —«MPS baja del $0.9\times$ […] en 28 y del $0.75\times$ en
  22; Ray, en 28 y 23; el Modelo Unificado, en 26 y 17» y «tres corridas de MPS
  y tres de Ray contra siete del Modelo Unificado» (`:347-352`)— sólo se
  reproducen con el baseline de la misma configuración. Con el denominador de
  las tablas dan 25/21, 26/20 y 21/14, y el conteo por debajo de la mitad pasa a
  4/4/6. No es un detalle de presentación: la conclusión cualitativa que el
  párrafo extrae —«MPS y Ray ganan más seguido y el Modelo Unificado gana más
  fuerte»— se apoya en un 7 contra 3 que, con la métrica del resto del capítulo,
  es un 6 contra 4.
- **Qué haría falta**: unificar el denominador con el de las tablas, o —si hay
  una razón para el de la misma configuración— decirlo en el cuerpo del texto,
  no sólo en el epígrafe, y dar los dos conteos, porque la lectura cambia.

### 4. La fila "Ray" de la Tabla 5.2 es el máximo sobre cuatro planificadores, elegido por experimento, y el epígrafe no lo dice

- **Gravedad**: mayor
- **Dónde**: p. 55, Tabla 5.2 (`src/table_summary_speedup.tex`) y p. 55-56,
  `src/experiments.tex:316-321`; también el epígrafe de la Figura 5.5 (p. 63,
  `:526-527`).
- **Cita**: «sin compilar, MPS y Ray quedan indistinguibles y el Modelo
  Unificado detrás […] El número más alto de esa columna es el $1.64\times$ de
  MPS, y **MPS no gana ningún tipo de carga por sí sola**» (p. 55-56). Epígrafe
  de la tabla: «Media geométrica del *speedup* contra el *baseline* secuencial
  **sin** compilar».
- **El problema**: reconstruí la tabla desde las Tablas 5.3–5.5. Los seis
  valores de la fila Ray (1.63 / 1.28 en "Todos" y 1.97 / 1.68 en "HPO")
  reproducen exactamente **si y sólo si** Ray entra con el planificador más
  rápido de cada experimento. Con FIFO —la única fila en la que Ray hace el
  mismo trabajo que las demás estrategias— la media de "Todos" cae de 1.63 a
  **1.51** y la de HPO de 1.97 a **1.49**, es decir por debajo del 1.69 de MPS.
  O sea: las dos afirmaciones que el texto extrae de esa tabla ("MPS y Ray
  indistinguibles" y "Ray [lidera] la búsqueda de hiperparámetros") se dan
  vuelta a igual trabajo. El propio documento sabe esto: §5.3.2 p. 63 lo explica
  en prosa (`:565-576`), §5.9 lo menciona al pasar (`:1446-1447`) y la Tabla
  5.10 abre las dos filas de Ray — pero eso ocurre siete y cuarenta páginas
  después de que se saque la conclusión. Además, tomar el máximo sobre cuatro
  planificadores seleccionado con los mismos datos con que se reporta es un
  estimador sesgado al alza, y ese sesgo no se acota. La Figura 5.5 arrastra el
  mismo defecto en versión más fuerte: su epígrafe no dice qué planificador
  muestra, y por la convención de §5.2.1 (p. 55) muestra HB en E13 y ASHA en los
  otros tres — la serie "Ray" del gráfico no es una configuración, son tres.
- **Qué haría falta**: dar en la Tabla 5.2 las dos filas de Ray —FIFO y mejor
  planificador— como ya hace la Tabla 5.10, y reescribir el párrafo de p. 55-56
  sobre la fila comparable. En la Figura 5.5, nombrar el planificador de cada
  panel en el propio gráfico.

### 5. La ley de escala $K^{0.54}$ la sostiene un solo experimento, y no se reproduce desde las tablas

- **Gravedad**: mayor
- **Dónde**: pp. 56-57, `src/experiments.tex:357-364` y Figura 5.2.
- **Cita**: «el Modelo Unificado escala como $K^{0.54}$ mientras MPS y Ray se
  quedan en $K^{0.12}$ y $K^{0.25}$, es decir casi indiferentes al tamaño del
  grupo» — y antes: «Una última lectura agregada, y es la que más adelante
  sostiene la síntesis».
- **El problema**: tres cosas. (a) **No se reproduce**: ajustando mínimos
  cuadrados en log-log sobre las 30 celdas publicadas obtengo 0.17 (MPS), 0.30
  (Ray) y 0.59 (MU), no 0.12 / 0.25 / 0.54; y el capítulo no documenta qué
  puntos entran, si se ajusta por configuración de compilación o agregado, ni
  con qué pesos, de modo que el lector no puede verificarlo. (b) **No es
  robusto**: quitando el par del MLP (E05/E06) los exponentes pasan a MPS 0.32,
  Ray 0.44 y MU 0.32 — se invierte el orden y la conclusión desaparece;
  quitando sólo E06, el del Modelo Unificado cae de 0.59 a 0.33. El resultado lo
  fija **un** experimento, el único con $K=15$ y por lo tanto el de máximo brazo
  de palanca en un eje logarítmico. (c) **Ese experimento es el menos
  representativo del problema que la tesina plantea**: en E06 la GPU está
  ociosa el 89–91 % del tiempo ($U = 9.3$ % en el baseline y 10.8 % en el Modelo
  Unificado, Tabla 5.3), de modo que el $5.78\times$ mide sobrecosto de
  lanzamiento en el *host*, no compartición de un dispositivo saturado. A eso se
  suma que la regresión mezcla quince experimentos que difieren en modelo,
  *dataset* y tipo de carga, cuando la propia §5.2 (p. 52, `:138-142`) reconoce
  que $K$ sólo queda aislado en tres pares.
- **Qué haría falta**: documentar el ajuste (puntos, configuración, método),
  publicar un intervalo de confianza o al menos el análisis de sensibilidad a
  E06, y presentar en paralelo el exponente por par controlado —E03/E04 da 0.61,
  E01/E02 da 0.22 y E05/E06 da 0.79 para el Modelo Unificado—, que es la
  evidencia limpia y muestra una dispersión que un único número de dos decimales
  esconde.

### 6. Error de hecho en el criterio de selección: E08/E10 no comparten *dataset*

- **Gravedad**: mayor
- **Dónde**: p. 52, `src/experiments.tex:127-129`, contra la Tabla 5.1 (p. 52) y
  contra `src/experiments.tex:138-142`.
- **Cita**: «varios pares comparten modelo y *dataset* y difieren solo en $K$
  ---E05/E06, E01/E02, E03/E04, **E08/E10**---, que es la única forma de aislar
  cómo escala cada estrategia con el número de trabajos concurrentes sin que
  cambie nada más.»
- **El problema**: la Tabla 5.1, doce líneas más arriba, dice que E08 es
  ResNet-18 sobre **CIFAR-100** y E10 es ResNet-18 sobre **CIFAR-10**. El par no
  comparte *dataset* y por lo tanto no aísla $K$: entre E08 y E10 cambian $K$
  (3→5), el *dataset* y el número de clases. Y el párrafo siguiente de la misma
  página (`:138-142`) enumera correctamente sólo tres pares aislados —E03/E04,
  E01/E02, E05/E06— sin incluir E08/E10, de modo que el capítulo se contradice
  consigo mismo en la misma página. No es inocuo: el pasaje se usa para
  justificar que el efecto de $K$ está bien medido, y sobrevende de cuatro casos
  lo que son tres.
- **Qué haría falta**: sacar E08/E10 de la lista de `:128`, o —si el par se
  quiere conservar como evidencia débil— decir explícitamente que ahí cambian
  dos variables.

### 7. El contraste E05/E04 no mide "tamaño del modelo": cambia la tarea, la modalidad, la familia y el *dataset*

- **Gravedad**: mayor
- **Dónde**: pp. 52-53, `src/experiments.tex:144-158`.
- **Cita**: «el contraste entre un MLP y un ResNet-50 le cuesta de
  $2.43\times$ a $1.22\times$» […] «Queda un reparo […]: en tres de esos cuatro
  contrastes cambia también el *dataset*.»
- **El problema**: el reparo está bien planteado pero subestima el confundido.
  E05 es un MLP de regresión sobre California Housing (tabular) y E04 es un
  ResNet-50 de clasificación sobre CIFAR-100 (imágenes). Entre los dos cambian
  la tarea, la modalidad de entrada, la familia arquitectural, el *dataset* y el
  régimen de cuello de botella —$U$ del baseline: 9.0 % contra 55.2 %—, no
  solamente el tamaño. Atribuir el salto de $2.43\times$ a $1.22\times$ al
  tamaño del modelo es una lectura entre varias igualmente compatibles con el
  dato; la más simple es "carga acotada por el *host*" contra "carga acotada por
  la GPU", que la propia columna $U$ sugiere. Nótese además que la clase
  "Pequeño" de la Tabla 5.1 agrupa un MLP tabular, un SimpleCNN y MobileNetV3-S,
  y que el capítulo nunca define el criterio de la taxonomía (¿parámetros?
  ¿FLOPs? ¿memoria de activaciones?), de modo que el eje "tamaño" no tiene una
  definición operable.
- **Qué haría falta**: definir la clase de tamaño con una cifra (parámetros y
  pico de VRAM por *job*, que el estimador ya perfila según
  `method.tex:1219-1222`), y reconocer que E05/E04 varía la tarea, no sólo el
  *dataset*. El único contraste de tamaño realmente limpio es E12/E13, y el
  texto ya admite que es el que "no le mueve nada".

### 8. No hay control ni mención del régimen térmico, del reloj, del calentamiento ni del orden de las corridas

- **Gravedad**: mayor
- **Dónde**: p. 50-51, §5.1 completa (`src/experiments.tex:11-68`).
- **Cita**: la sección enumera GPU, versiones de software, modo de cómputo y
  protocolo de medición, y sobre el punto no dice nada; la palabra *warm-up*
  aparece ocho veces en el capítulo (`:480`, `:492`, `:562`, `:1315`, …) y las
  ocho se refieren a `torch.compile`, nunca al protocolo de medición.
- **El problema**: la métrica del capítulo es *wall-clock* sobre una T4 de nube
  (70 W, refrigeración pasiva, sin control de flujo de aire por parte del
  usuario). Las estrategias concurrentes llevan la utilización de ~50-60 % a
  98-99 % (E04: 55.2 → 98.4; E11: 58.5 → 98.6; E13: 62.7 → 97.6), es decir
  ponen la placa en un régimen térmico que el baseline nunca alcanza. Eso es
  exactamente la condición en que aparecen el *throttling* por temperatura y la
  caída de reloj sostenido, y el efecto va **en contra** de las estrategias
  concurrentes, no a favor — pero como no se controla, el lector no sabe si los
  *speedups* están subestimados ni en cuánto. Faltan además: si se fijaron los
  relojes (`nvidia-smi -lgc`), si el modo de persistencia estaba activo, si hubo
  enfriamiento entre corridas, si se descartaron iteraciones de calentamiento
  antes de medir, y —sobre todo— **en qué orden se ejecutaron las 432 corridas
  de la campaña principal**. Si el orden fue agrupado por estrategia (que es lo
  natural con MPS, porque exige levantar el daemon y cambiar el modo de cómputo
  del dispositivo), entonces cualquier deriva térmica o de vecino ruidoso de la
  instancia queda perfectamente confundida con el factor "estrategia".
- **Qué haría falta**: un párrafo en §5.1 que declare el orden de ejecución
  (idealmente aleatorizado dentro de bloques, o al menos declarado), el estado
  del reloj y la persistencia, y el protocolo de calentamiento. Si el orden fue
  agrupado por estrategia, decirlo y listarlo como amenaza a la validez.

### 9. §5.3 saca la conclusión que §5.1 declaró inválida

- **Gravedad**: mayor
- **Dónde**: p. 50, `src/experiments.tex:38-43` contra p. 63,
  `src/experiments.tex:551-552`.
- **Cita**: §5.1: «la comparación entre MPS y Ray **no aísla el efecto del
  orquestador**, sino que contrasta dos formas completas de compartir el
  dispositivo». §5.3.2: «Como **mecanismo de concurrencia** Ray queda por detrás
  de MPS también acá; lo que lo pone primero es la poda.»
- **El problema**: la segunda frase es precisamente la inferencia que la primera
  prohíbe. Con MPS corriendo en modo *exclusive process*, con el daemon activo y
  con un tope de SMs por cliente, y Ray en modo *default*, la diferencia
  observada agrega el mecanismo de compartición, el modo del dispositivo y la
  política de admisión; llamarla "mecanismo de concurrencia" atribuye a uno de
  los tres lo que miden los tres. La misma lectura aparece en §5.3.1 (`:466-468`),
  donde se ordena MPS por delante de Ray en cuatro ensambles.
- **Qué haría falta**: reescribir esas conclusiones como comparaciones entre
  despliegues completos —que es como §5.1 las define— o agregar una corrida de
  Ray con MPS activo, que aislaría el orquestador y es barata: son cuatro
  experimentos.

### 10. El tope de SMs por cliente MPS no se menciona en §5.1 y no es la configuración por omisión

- **Gravedad**: mayor
- **Dónde**: p. 50, `src/experiments.tex:35-43`; el tope está en
  `src/method.tex:108-126` y no se cruza desde el Capítulo 5.
- **Cita**: `method.tex:115-117`: «Por omisión NVIDIA no impone ningún tope y
  cada cliente puede solicitar la totalidad de los SMs […] Esta implementación
  fija en cambio un tope de $\lfloor 100/k^* \rfloor$ por ciento».
- **El problema**: el párrafo "Modo de cómputo del dispositivo" de §5.1 dice
  cuál es la configuración de GPU de cada estrategia y omite el único parámetro
  de MPS que cambia el resultado. Todos los números de MPS del capítulo están
  medidos con `CUDA_MPS_ACTIVE_THREAD_PERCENTAGE` acotado, que es una desviación
  deliberada del comportamiento por omisión. La justificación de
  `method.tex:122-126` (hacer explícito y uniforme el nivel de concurrencia) es
  razonable, pero el tope penaliza a MPS justamente donde el Modelo Unificado
  gana más: en E05 y E06 la GPU está ociosa el 85-90 % del tiempo, y ahí impedir
  que un cliente expanda sobre SMs vacíos es pérdida pura. El $5.78\times$ de
  E06 contra el $1.75\times$ de MPS se lee, tal como está el capítulo, como una
  propiedad de MPS, cuando es en parte una consecuencia de una decisión de
  configuración de esta implementación.
- **Qué haría falta**: declarar el tope en §5.1 con su valor por experimento, y
  correr al menos E05/E06 y un experimento saturado con MPS sin tope para acotar
  cuánto del margen se debe a la configuración y cuánto al mecanismo.

### 11. El "factorial completo de $4\times2\times15$" no es completo ni cierra con las 504 corridas

- **Gravedad**: menor
- **Dónde**: p. 53, `src/experiments.tex:160-176`; p. 50,
  `src/experiments.tex:29`.
- **Cita**: «El banco es entonces un factorial completo de $4 \times 2 \times
  15$ celdas, cada una repetida tres veces.» / «El entorno de software es por lo
  tanto homogéneo entre las 504 corridas de ambas campañas.»
- **El problema**: $4\times2\times15\times3 = 360$, pero en HPO el banco corre
  siete ejecutores (baseline, MPS, cuatro planificadores de Ray y el Modelo
  Unificado), como muestra la Tabla 5.5: $11\times4\times2\times3 +
  4\times7\times2\times3 = 432$ corridas en la campaña principal. El diseño no
  es entonces un factorial cruzado completo: el factor "planificador" está
  **anidado** dentro de Ray y sólo existe en HPO, lo que lo vuelve desbalanceado
  y limita justamente la estimación de interacciones que el párrafo reivindica.
  Y el lector no tiene cómo llegar de 360 (ni de 432) a las 504 declaradas en
  p. 50, porque el diseño de la ablación —seis configuraciones × seis
  experimentos × dos corridas = 72— nunca se explicita como conteo.
- **Qué haría falta**: corregir la descripción a "$4\times2\times11$ cruzado más
  $7\times2\times4$ con el planificador anidado en Ray", y dar el desglose
  aritmético de las 504.

### 12. La explicación de E03 no ordena su propio par

- **Gravedad**: menor
- **Dónde**: p. 60, `src/experiments.tex:456-465`.
- **Cita**: «Es además el ensamble donde compilar más lo mejora: el mismo grupo
  pasa a $1.13\times$, por encima del *baseline*, porque sus 976 s están muy por
  encima del punto de equilibrio de esta estrategia.»
- **El problema**: si el mecanismo fuera la duración disponible para amortizar
  el *warm-up*, E04 debería beneficiarse al menos tanto: mismo modelo, mismo
  *dataset*, y una corrida no compilada **más larga** (1404 s contra 976 s). Sin
  embargo E03 mejora un 38 % al compilar (976→605 s) y E04 sólo un 15 %
  (1404→1194 s). La duración, por sí sola, ordena al revés. La explicación
  alternativa —compilar elimina el sobrecosto de vectorización que a $K=2$ no
  tiene entre qué repartirse, que es el mismo mecanismo que el propio párrafo
  invoca dos frases antes— es la que sí distingue los dos casos, pero el texto
  las presenta como "los dos hechos son el mismo" sin medir nada que las separe.
- **Qué haría falta**: o bien medir el costo de *warm-up* por separado (el
  *framework* ya registra tiempo por *job*, `method.tex:1239-1241`) y mostrar
  que la fracción amortizada explica el orden, o bien atribuir la mejora de E03 a
  la eliminación del sobrecosto de `vmap` a $K$ bajo y no a la duración.

### 13. "La poda aporta entre un 20 y un 30 %" no cubre los casos citados

- **Gravedad**: menor
- **Dónde**: p. 61, `src/experiments.tex:537-539`; p. 63,
  `src/experiments.tex:549-551`.
- **Cita**: «En E12, ASHA tarda 134 segundos contra 190 de FIFO; en E15, 643
  contra 789. La poda aporta entre un 20 y un 30 %.»
- **El problema**: ASHA contra FIFO sin compilar da 29.5 % en E12, 26.5 % en
  E13, 19.0 % en E14 y **18.5 % en E15**. El segundo de los dos ejemplos que el
  texto elige para ilustrar el rango cae fuera del rango. La segunda formulación
  (p. 63) repite el problema citando E14, que es 19.0 %.
- **Qué haría falta**: decir "entre un 18 y un 30 %", o dar los cuatro valores.

### 14. Errores y huecos menores de presentación

- **Gravedad**: menor
- **Dónde y qué**:
  - p. 55, `src/experiments.tex:280`: «los cuatro por dos configuraciones dan
    catorce entradas de clave». $4\times2=8$; las catorce salen de los siete
    ejecutores por dos configuraciones.
  - p. 54, `src/experiments.tex:242`: «Las **cinco dimensiones** cubren los
    mismos quince experimentos». Las cinco dimensiones no se enumeran en ningún
    lugar previo del documento; el lector tiene que inferirlas de los títulos de
    las secciones que vienen después.
  - p. 56, `src/experiments.tex:347` y epígrafe de la Figura 5.1: se llama
    "corridas" a las treinta celdas (quince experimentos × dos configuraciones),
    cuando §5.1 usa "corrida" para las tres repeticiones independientes. Cada
    una de esas treinta ya es una media de tres, de modo que el lector puede
    entender $n=30$ donde hay 30 medias sobre 90 ejecuciones.
  - §5.1 remite a §3.10 por el procedimiento de energía; §3.10
    (`prev_concepts.tex:503-506`) dice que «la frecuencia de muestreo determina
    la precisión de la estimación» y nunca da la frecuencia efectivamente usada.
    La columna **Ef. (m/J)** de las Tablas 5.3–5.5 depende de ese parámetro.
  - §5.1 no remite al artefacto público de `publications.tex:9`, que es donde
    están las 504 corridas crudas. Debería, y es lo primero que busca un lector
    que quiera reproducir.

### 15. En ensamble, el Modelo Unificado no hace exactamente el mismo trabajo que el *baseline*

- **Gravedad**: menor
- **Dónde**: p. 55, `src/experiments.tex:291-292`; p. 57,
  `src/experiments.tex:435-438`.
- **Cita**: «En ensamble y validación cruzada las cuatro estrategias reciben el
  mismo trabajo y la pregunta es cuál lo termina antes.» / «permite alimentar a
  los quince sub-modelos con un solo DataLoader: **todos consumen exactamente la
  misma partición**.»
- **El problema**: un solo DataLoader compartido implica que los $K$ miembros
  del comité ven los mismos lotes en el mismo orden. En un ensamble profundo la
  diversidad entre miembros proviene de la inicialización *y* del orden de los
  lotes; si el baseline secuencial reordena por miembro y el Modelo Unificado no,
  entonces no está haciendo el mismo trabajo, está haciendo un trabajo
  ligeramente distinto —y más barato— que el resto. El capítulo no dice si la
  semilla y la política de barajado son las mismas entre estrategias
  (`method.tex:30` lista la semilla como parámetro del *job*, pero §5.1 no la
  fija). §5.7 mide la invariancia de calidad y ahí el $\Delta$acc del Modelo
  Unificado es -0.2 pp, lo que acota empíricamente el daño; pero la premisa
  "mismo trabajo" con que §5.3 licencia la comparación de tiempos queda sin
  sostener para ese caso.
- **Qué haría falta**: una frase en §5.1 sobre semillas y barajado por estrategia,
  y en §5.3.1 acotar la afirmación: el ahorro del *loader* compartido cambia la
  correlación entre miembros, y el costo de eso se mide en §5.7, no en §5.3.

## Preguntas de defensa

1. ¿Cuáles fueron el $k^*$ y el $w^*$ efectivos en cada experimento y para cada
   estrategia? Concretamente: en E06 ($K=15$, T4 de 16 GB), ¿MPS y Ray llegaron a
   tener los quince trabajos activos a la vez, o el *pool* de ventana deslizante
   los sirvió en tandas? Si fueron tandas, ¿qué mide entonces el eje "Jobs del
   grupo ($K$)" de la Figura 5.2 para esas dos estrategias?

2. El tope de $\lfloor 100/k^* \rfloor$ % de SMs por cliente MPS no es la
   configuración por omisión de NVIDIA y no aparece en §5.1. ¿Cuánto cambia el
   $1.75\times$ de MPS en E06 —donde la GPU está ociosa el 85 % del tiempo— si se
   corre MPS sin tope? ¿Y el $1.64\times$ de la Tabla 5.2?

3. Con $n=3$ y sin dispersión publicada, ¿qué respalda la afirmación de que "MPS
   lidera los cinco experimentos" de validación cruzada, si en E09 la ventaja
   sobre Ray es de 3 segundos sobre 285 (1 %)? ¿Cuál fue el desvío entre las tres
   repeticiones en esa celda, y en la de E04 donde la tabla resalta 1021 s sobre
   1023 s?

4. La Figura 5.1 divide por el secuencial de la misma configuración y las Tablas
   5.3–5.5 por el secuencial sin compilar. Con el denominador de las tablas, el
   conteo por debajo de la mitad del tiempo pasa de 3/3/7 a 4/4/6 y el "28 de 30"
   de MPS pasa a 25 de 30. ¿Por qué el cambio de denominador, y sigue en pie "el
   Modelo Unificado gana más fuerte"?

5. La fila Ray de la Tabla 5.2 es el máximo sobre cuatro planificadores elegido
   por experimento. Con FIFO —la única fila comparable a igual trabajo— la media
   de "Todos" cae de 1.63 a 1.51 y la de HPO de 1.97 a 1.49, por debajo del 1.69
   de MPS. La Tabla 5.10 sí abre las dos filas: ¿por qué la tabla que abre la
   sección, y de la que se saca la conclusión, no lo hace?

6. Quitando E05 y E06 del ajuste, el exponente del Modelo Unificado cae de 0.54 a
   0.32 y Ray pasa a escalar mejor (0.44); quitando sólo E06, cae a 0.33. ¿Qué
   queda de la "ley de escala" si la sostiene un único experimento sobre un MLP
   tabular donde la GPU está ociosa el 90 % del tiempo? ¿Y cómo se reconcilia con
   que la propia §5.2 diga que $K$ sólo se aísla en tres pares?

7. §5.1 declara que la comparación MPS-vs-Ray no aísla el orquestador; §5.3.2
   concluye que "como mecanismo de concurrencia Ray queda por detrás de MPS".
   ¿Cómo se sostiene esa conclusión con el diseño declarado, y por qué no se
   corrió Ray bajo MPS, que son cuatro experimentos y cerraría la pregunta?

---

# J07 — informe completo

# Capítulo 5, §5.4–§5.7 (pp. 64–83) — revisión

## Veredicto

El tramo está bien escrito y, en lo conceptual, es de lo mejor del capítulo: el
autor separa potencia de tiempo en lugar de leer la energía como sinónimo de
velocidad, y trata la utilización de NVML con la corrección que la métrica
exige —temporal, no de ocupación— hasta convertir esa distinción en el
argumento central de §5.6. Lo que frena al tramo es de otra clase. Primero, la
instrumentación energética nunca se documenta lo suficiente como para sostener
sus propias conclusiones: no hay frecuencia de muestreo, ni una sola potencia
absoluta en vatios, ni datos de *throttling*, y el patrón de los resultados
—potencia relativa exactamente $1.00\times$ en los modelos grandes y dispersa
solo en los pequeños— es indistinguible de un techo de potencia de la T4.
Segundo, §5.7 concluye invariancia donde la evidencia solo sostiene ausencia de
detección, y sus propias Figuras 5.20 y 5.21 muestran que las doce celdas
detectadas en la rama sin compilar apuntan **todas** al mismo lado —peor
calidad—, contra lo que el texto afirma. Tercero, hay inconsistencias numéricas
verificables entre el texto y la Tabla 5.8, y entre el texto y las figuras que
cita, que un jurado detecta con una calculadora.

## Fortalezas

- **Separar potencia de tiempo (Fig. 5.10, `experiments.tex:722-745`).** Es la
  decisión metodológica más valiosa del tramo. La mayoría de los trabajos de
  compartición de GPU reportan energía sin abrir el producto y concluyen
  eficiencia donde solo hay velocidad; acá el autor lo abre explícitamente y
  concluye lo contrario de lo que le convendría ("el ahorro de energía es casi
  enteramente el de haber terminado antes"). Se lo debe reconocer.
- **El tratamiento de `utilization.gpu` (§5.1 `experiments.tex:58-70`, §5.6
  completa).** El documento sabe que NVML mide fracción de tiempo con al menos
  un *kernel* activo y no ocupación de SMs, lo dice tres veces (§2, §4.2, §5.1),
  cita la fuente correcta (`nvmlUtilization_t`), justifica por qué no midió
  ocupación espacial (`ncu`/CUPTI serializan y destruyen el *wall-clock* que es
  el eje del trabajo) y construye con eso un argumento no trivial: *a igual
  tiempo, menos utilización es mejor* (`experiments.tex:985-994`). La objeción
  que yo traía preparada para este tramo el documento ya la contesta.
- **Honestidad sobre el artefacto del *caching allocator*** en E03
  (`experiments.tex:778-788`), y el uso de la VRAM de E03 para descartar
  *spilling* como causa del $0.70\times$ (`experiments.tex:849-856`). Es un
  argumento correcto que va contra el interés del autor.
- **Distinguir energía total de energía por muestra en HPO**
  (`experiments.tex:688-700`): "el ahorro proviene de descartar trabajo, no de
  realizarlo con menos energía". Es la lectura correcta.
- **Restringir Ray a FIFO en el análisis de calidad** (`experiments.tex:1098-1106`)
  y aislar el costo de la poda dentro de Ray. El diseño de la comparación es el
  adecuado.
- **El par E05/E06 como control negativo bit a bit** (`experiments.tex:1191-1212`):
  es el único punto del banco donde una diferencia es atribuible sin ambigüedad
  a la estrategia, y el autor lo identifica como tal.

## Objeciones

### 1. La conclusión "concurrir no hace que la placa tire más" no se distingue de un techo de potencia del dispositivo

- **Gravedad**: bloqueante
- **Dónde**: p. 67–68 y `src/experiments.tex:738-757`
- **Cita**: "la mediana de la potencia media relativa es $1.03\times$ en MPS,
  $1.02\times$ en Ray y $1.00\times$ en el Modelo Unificado […] Concurrir no
  hace que la placa tire más" / "la potencia relativa media queda en
  $0.99$–$1.00\times$ en los modelos grandes […] y solo en los pequeños se
  separa: $1.46\times$ en Ray".
- **El problema**: el patrón que el documento reporta es exactamente el que
  predice un límite de potencia de la placa, no el que predice una
  insensibilidad de la potencia a la concurrencia. La T4 tiene una envolvente
  de 70 W y en los modelos grandes el propio *baseline* ya opera cerca de
  saturarla; ahí ninguna estrategia puede subir la potencia, y la unidad
  aparece con una exactitud sospechosa ($0.99$–$1.00\times$ para las tres
  estrategias a la vez). En los modelos pequeños, donde queda margen bajo el
  techo, la potencia sí se separa hasta $1.46\times$. Las dos hipótesis
  —"concurrir no aumenta la potencia" y "la placa está clavada en su tope"— son
  observacionalmente equivalentes con los datos publicados, y el documento no
  aporta nada para separarlas: **en toda la tesina no hay un solo valor de
  potencia en vatios, ni el TDP del dispositivo, ni relojes de SM, ni
  `nvmlDeviceGetCurrentClocksThrottleReasons`** (verificado por búsqueda: la
  única aparición de "vatios" es la definición en `prev_concepts.tex:494`). La
  conclusión, además, es la que el Capítulo 6 hereda (`conclusions.tex:41-42`),
  de modo que la generalización a aceleradores con otra envolvente —A100, H100,
  L4— queda sin sustento.
- **Qué haría falta**: reportar la potencia media absoluta en W por celda (o al
  menos por clase de tamaño), el límite de potencia vigente en la instancia, y
  la fracción del tiempo con `SW_POWER_CAP` o `HW_SLOWDOWN` activos. Si en la
  clase grande la placa está en el tope, decirlo y acotar la conclusión a "bajo
  saturación de la envolvente térmica la potencia no discrimina estrategias",
  que es una afirmación distinta y defendible.

### 2. La instrumentación de energía no está documentada al nivel que sus conclusiones exigen

- **Gravedad**: bloqueante
- **Dónde**: p. 64 (toda §5.4), `src/experiments.tex:25-26`,
  `src/prev_concepts.tex:493-506`, `src/method.tex:141-144`
- **Cita**: "La frecuencia de muestreo determina la precisión de la estimación:
  frecuencias bajas pueden perder variaciones rápidas de potencia, mientras que
  frecuencias muy altas introducen *overhead* de CPU"
  (`prev_concepts.tex:503-506`).
- **El problema**: el documento enuncia que la frecuencia de muestreo gobierna
  el error de $E=\sum_i P_i\,\Delta t_i$ y **nunca dice cuál usó**. Con eso, el
  error de integración no es acotable por el lector, y las diferencias que la
  sección declara relevantes son del orden de la incertidumbre que no se acotó:
  "28 de las 45 combinaciones caen dentro del $\pm 5$ %" es una afirmación sobre
  una banda del 5 % emitida por un instrumento cuyo error de discretización no
  se cuantificó. Hay tres agravantes concretos: (a) el sensor de potencia de
  Turing se actualiza a intervalos propios y `nvmlDeviceGetPowerUsage` puede
  devolver el mismo valor en muestreos consecutivos, lo que sesga la suma; (b)
  los experimentos más cortos del banco duran decenas de segundos (E05, 28 s
  según `experiments.tex:1352`), de modo que el número de muestras
  independientes por corrida puede ser de dos dígitos; (c) el documento nunca
  dice si la ventana de medición incluye el *warm-up* de `torch.compile`, dato
  necesario para leer el "10 % más" que compilar le cuesta al *baseline*
  (`experiments.tex:617-620`). Además, la energía reportada es del **borde de la
  placa**: excluye el anfitrión. Eso está dicho una vez en
  `related.tex:273-277` pero no en el Capítulo 5, y es material aquí, porque las
  estrategias se diferencian precisamente en cuántos procesos y cuántos
  *workers* de DataLoader levantan en la CPU.
- **Qué haría falta**: declarar el intervalo de muestreo y el mecanismo (hilo de
  fondo, `pynvml`), reportar el número de muestras por corrida, verificar
  empíricamente que dos lecturas consecutivas no se repiten, y agregar en §5.4
  una oración que acote la métrica a energía de dispositivo, no de sistema.

### 3. §5.7 concluye invariancia donde solo hay ausencia de detección, y las desviaciones detectadas tienen todas el mismo signo

- **Gravedad**: bloqueante
- **Dónde**: p. 76–80, `src/experiments.tex:1085-1096`, `1113-1127`,
  `1157-1160`, `1214-1218`
- **Cita**: "una estrategia no degrada el entrenamiento si su diferencia contra
  el *baseline* es menor que la que el *baseline* muestra consigo mismo" /
  "El apartamiento tampoco tiene signo ---hay celdas por encima y por debajo del
  *baseline* en ambas métricas---, que es lo que distingue el ruido de una
  degradación" / "En conjunto, los resultados sostienen que las tres estrategias
  de concurrencia preservan la calidad del entrenamiento".
- **El problema**: son tres fallas encadenadas.
  1. **El criterio del signo se contradice con las propias figuras.** El "tampoco"
     de `experiments.tex:1160` extiende a la rama sin compilar la afirmación de
     que el apartamiento no tiene signo. No es así: en la Figura 5.20 las cinco
     celdas marcadas (E01 ×2, E14 ×3) están **todas por debajo** del cero, y en
     la Figura 5.21 las siete celdas marcadas (E01 ×2, E03, E07, E14 ×3) están
     **todas por encima** del cero, es decir, con pérdida mayor. Doce de doce
     desviaciones detectables apuntan a peor calidad. Bajo el nulo simétrico que
     el propio autor invoca, eso es $2^{-12}\approx 2\times10^{-4}$. Aplicando el
     criterio del documento a los datos del documento, la conclusión se invierte.
  2. **La banda es la referencia equivocada.** La banda es $\pm 2$ sd de las
     corridas del *baseline*, pero lo graficado es una **diferencia** entre dos
     medias de tres corridas, cuyo desvío es $s\sqrt{2/3}\approx0.82\,s$. Comparar
     una diferencia de medias contra $\pm 2s$ es usar un umbral ~2.4 veces más
     ancho que el que corresponde: el criterio es laxo, y aun así 27 de 156
     celdas (17 %) lo violan. La figura tampoco dice si cada barra es una media
     de tres corridas o una corrida sola, y de eso depende por completo cómo se
     lee "34 caen dentro de la banda".
  3. **No se testea equivalencia.** El documento reconoce el problema
     ("la banda funciona como referencia de magnitud y no como prueba de
     hipótesis", `experiments.tex:1110-1112`) y luego afirma igual la conclusión
     fuerte. Con bandas de hasta $\pm 6{,}7$ puntos, "invariancia" significa "no
     detectamos diferencias menores a 6,7 pp", que sobre una *accuracy* de 52 %
     en E13 no es una afirmación de invariancia. Y el argumento de
     `experiments.tex:1122-1127` —las celdas fuera de banda se concentran donde
     la banda es angosta, luego "lo que cambia no es el efecto sino la capacidad
     de detectarlo"— sostiene con la misma fuerza la lectura opuesta: hay un
     efecto de ~1 pp en todas partes y solo se ve donde el ruido es chico.
- **Qué haría falta**: (a) reportar, por experimento, la **mínima diferencia
  detectable** con $n=3$, y reformular el resultado como no-inferioridad dentro
  de ese margen; (b) hacer un TOST con un margen declarado de antemano (p. ej.
  $\delta = 1$ pp) en lugar de contar celdas; (c) comparar la diferencia contra
  el desvío de la **diferencia**, no contra el del *baseline*; (d) hacer y
  reportar el test de signos sobre las celdas detectadas, y si da lo que da,
  cambiar el título de la sección por algo como "Sensibilidad de la calidad a la
  concurrencia" y la conclusión por "no se detecta degradación por encima de
  $\delta$; las desviaciones detectables son consistentemente negativas y de
  magnitud $\le 1{,}4$ pp".

### 4. El resultado de calidad no cubre el mecanismo donde el atajo sería real: la diversidad del ensamble

- **Gravedad**: bloqueante (para el alcance declarado de §5.7)
- **Dónde**: p. 76 y 80, `src/experiments.tex:1069-1076` y `1214-1218`; el
  mecanismo está en `src/appendix.tex:313-350` (Observación `rem:apx:order`)
- **Cita**: §5.7, `experiments.tex:1072-1075`: "si no se sostuviera, los números
  anteriores no medirían una aceleración sino un atajo". Apéndice,
  `appendix.tex:345-350`: "Ninguna medición del Capítulo 5 es sensible a esa
  pérdida: la evaluación de calidad reporta la exactitud de cada sub-modelo por
  separado y no la del comité agregado, que el banco no calcula".
- **El problema**: en ensambles, el Modelo Unificado alimenta a los $K$
  sub-modelos con un único DataLoader y "todos consumen exactamente la misma
  partición" (`experiments.tex:436-437`), de donde salen sus mejores resultados
  del capítulo: el $5.78\times$ de E06, el 16 % de energía y los 624 MB contra
  2843 de MPS. El apéndice demuestra que eso correlaciona perfectamente el orden
  y el aumento entre miembros, que la diversidad queda librada solo a la
  inicialización, que **el signo del efecto no es ambiguo** (menos diversidad no
  puede mejorar al comité) y que nada de lo medido lo detecta. Es decir: la
  sección cuyo propósito declarado es descartar el atajo usa una métrica —la
  media de las *accuracies* individuales— estructuralmente ciega al único atajo
  que el propio trabajo identifica, y cierra sin mencionarlo. La objeción no es
  que el trabajo ignore el problema (no lo ignora, lo demuestra en el apéndice);
  es que §5.7 afirma más de lo que el apéndice del mismo documento autoriza.
- **Qué haría falta**: dos cosas, ninguna cara. (a) Calcular, para los seis
  experimentos de ensamble, la *accuracy* del comité agregado (voto o promedio
  de probabilidades) y compararla entre estrategias: son predicciones ya
  guardadas o, en el peor caso, seis re-evaluaciones sin reentrenamiento. (b) Si
  eso no entra en el alcance, mover la Observación `rem:apx:order` al cuerpo de
  §5.7 y acotar explícitamente la conclusión: "las tres estrategias preservan la
  calidad *de cada modelo individual*; la calidad del ensamble agregado no se
  midió y el Modelo Unificado tiene un mecanismo identificado que la degradaría".

### 5. El texto de §5.6 y la Tabla 5.8 reportan estadísticos distintos sobre las mismas celdas, sin decirlo, y llegan a ordenar distinto

- **Gravedad**: mayor
- **Dónde**: p. 72–74, `src/experiments.tex:948-957` y `src/table_summary_util.tex`
- **Cita**: "Ray primero ---el 78, el 84 y el 73 % en ensamble, validación
  cruzada y búsqueda---, MPS después ---el 62, el 68 y el 66 %--- y el Modelo
  Unificado último ---el 54, el 52 y el 46 %---". La Tabla 5.8, citada dos
  párrafos antes, dice para esas mismas celdas: Ray 86.2 / 93.0 / 80.4; MPS
  76.7 / 72.7 / 65.7; Modelo Unificado 62.7 / 56.1 / 46.8.
- **El problema**: verifiqué celda por celda contra las Figuras 5.16–5.19. El
  texto reporta **medias** aritméticas y la tabla **medianas** (su nota al pie lo
  dice; el texto no dice nada). Ejemplos exactos: MPS en ensamble sin compilar,
  valores $\{74.8, 78.6, 91.3, 98.4, 12.5, 15.3\}$ → media $61.8$ (el "62" del
  texto), mediana $76.7$ (la tabla). Modelo Unificado en ensamble,
  $\{71.5, 88.1, 53.8, 90.0, 9.29, 10.8\}$ → media $53.9$ ("54"), mediana $62.7$.
  La brecha llega a 15 puntos porque la distribución es bimodal (E05/E06 son
  MLP). Peor: **el orden se invierte**. El texto dice que MPS ocupa menos en
  ensamble (62) que en validación cruzada (68); la tabla dice lo contrario
  (76.7 vs 72.7). Un lector que intente reconstruir el párrafo desde la tabla
  que el párrafo cita no puede. Se suma que las tres tablas resumen del capítulo
  usan agregados distintos sin justificarlo: media geométrica en 5.6 y 5.7,
  mediana en 5.8.
- **Qué haría falta**: usar el mismo estadístico en el texto y en la tabla, o
  decir en el texto "en media" cada vez; y unificar el agregado de las tres
  tablas resumen (o explicar por qué la utilización merece mediana y la energía
  media geométrica).

### 6. Los agregados por clase de tamaño de §5.4 y §5.6 se calculan sobre subconjuntos distintos, y el texto no lo dice

- **Gravedad**: mayor
- **Dónde**: p. 68, 72 y 75; `src/experiments.tex:747`, `925-928`, `950-952`, `995-1000`
- **Cita**: "Sobre los once experimentos del banco la potencia relativa media
  queda en $0.99$–$1.00\times$ en los modelos grandes" (`:747`) /
  "la GPU queda activa el 20 % del tiempo en la clase pequeña […] con el piso en
  E05 y E06 […] y el techo en E10, con un 60 %" (`:925-928`) /
  "el *baseline* ---que promedia un 44 % sobre los quince---" (`:950-952`) /
  "En modelos pequeños el *baseline* ocupa la GPU alrededor de un 25 %" (`:999`).
- **El problema**: los cuatro números salen de conjuntos distintos y el texto
  presenta a los cuatro como "el" valor. Verificado contra las Figuras 5.16–5.19:
  el "20 % en la clase pequeña" es la media sobre E05, E06, E07 y E09 (19.9 %),
  es decir excluyendo los cuatro experimentos de HPO; el "25 %" de la p. 75, para
  la **misma** magnitud, es la media sobre los seis pequeños incluyendo HPO
  (24.8 %); el "44 % sobre los quince" sí incluye los quince (43.7 %). Y "el
  techo en E10, con un 60 %" es falso sobre los quince: el *baseline* de E13
  ocupa 62.7 % según la Figura 5.19 del propio documento. Lo mismo pasa en §5.4:
  "los once experimentos" convive en el mismo párrafo con la Figura 5.10, cuyos
  paneles declaran $n=6$, $n=5$ y $n=4$ —los quince, agrupados por clase de
  tamaño— y con E15, que es de HPO y por lo tanto no está entre los once.
- **Qué haría falta**: fijar un solo conjunto por afirmación y decirlo en el
  texto ("sobre los once experimentos de ensamble y validación cruzada", "sobre
  los quince"), y corregir el "techo en E10" o acotarlo al subconjunto.

### 7. La Figura 5.18 impresa no es la que describen su epígrafe y el texto

- **Gravedad**: mayor
- **Dónde**: p. 74–75, `src/experiments.tex:974-984` y `995-1000`
- **Cita**: epígrafe: "un punto por par (experimento, estrategia) y **un panel
  por clase de tamaño, con los mismos ejes en los tres**". Texto: "Separar por
  clase de tamaño agrega además algo que el conjunto, mirado de una vez, no deja
  ver: la nube entera se corre hacia la derecha **panel a panel**".
- **El problema**: la figura impresa en la p. 74 tiene **un solo panel**, rotulado
  "(n=15)". No hay tres paneles por clase de tamaño, de modo que el argumento del
  párrafo siguiente —el corrimiento panel a panel— no puede leerse en la figura
  que lo sostiene. Además el rótulo $n=15$ contradice el "sobre los once
  experimentos" de la línea 995 y el $R^2=0.05$ que se le atribuye.
- **Qué haría falta**: regenerar la figura con los tres paneles, o reescribir
  epígrafe y párrafo para el panel único; y hacer coincidir el $n$ del rótulo con
  el conjunto sobre el que se calculó el $R^2$.

### 8. Los exponentes de las leyes de escala se reportan sin incertidumbre, con $K$ confundido con el tamaño del modelo y apoyados en dos puntos de alto apalancamiento

- **Gravedad**: mayor
- **Dónde**: p. 64–65 y 71–72; `src/experiments.tex:624-631`, `866-874`, `896-902`
- **Cita**: "el Modelo Unificado convierte $K$ en eficiencia a $K^{0.52}$, dos
  centésimas del $K^{0.54}$ con que lo convierte en tiempo […] Que los dos
  exponentes del Modelo Unificado coincidan es la forma cuantitativa de lo que el
  párrafo anterior dice con medianas" / "Con exponente $0.70$, duplicar el ancho
  del grupo cuesta un 62 % más de memoria; con $0.19$, un 14 %".
- **El problema**: tres cosas.
  1. **Sin intervalos, "coincidir" no significa nada.** $0.52$ y $0.54$ se
     declaran coincidentes sin un solo error estándar, sobre ajustes con la
     dispersión que la propia Figura 5.6 muestra (E06 en $5\times$ y $4.4\times$,
     E03 en $0.75\times$). El documento **sabe** cuál es el estándar: en §5.8
     reporta $F(3,52)=1.60$, $p=0.20$, solapamiento de intervalos y hasta la
     distinción entre "no muestran que dependa" y "muestran que no depende"
     (`experiments.tex:1290-1300`). Ese estándar no se aplica en §5.4 ni en §5.5.
  2. **$K$ está confundido con la clase de tamaño.** En el banco, el único
     experimento con $K=15$ es un MLP (E06) y el único con $K=2$ es ResNet-50
     (E03); los $K$ altos (8, 9, 15) son todos modelos pequeños. El costo fijo por
     proceso —contexto CUDA, búferes del DataLoader— pesa como fracción del
     modelo, de modo que el cociente de VRAM de MPS crece cuando el modelo es
     chico, y los modelos chicos son justo los de $K$ alto. El $K^{0.70}$ puede
     ser enteramente ese confundido y no una ley en $K$.
  3. **Apalancamiento.** En log-log, E06 ($\log 15$) y E03 ($\log 2$) son los
     extremos del eje y los extremos del valor: son ellos los que fijan la
     pendiente. Sacar E06 muy probablemente colapsa el $K^{0.52}$.
- **Qué haría falta**: reportar el intervalo de confianza de cada exponente y el
  $R^2$ (como se hace en §5.8), agregar un *leave-one-out* que muestre la
  sensibilidad a E06 y E03, y —esto es lo importante— controlar por clase de
  tamaño en el ajuste o declarar el confundido como amenaza a la validez.

### 9. La recomendación práctica de §5.4 sobre HPO contradice los números que la propia sección acaba de dar

- **Gravedad**: mayor
- **Dónde**: p. 66–67, `src/experiments.tex:688-694` y `706-709`
- **Cita**: "Ray con ASHA es el de menor energía *total* en E12 ($\approx 8\,269$ J
  frente a $\approx 10\,417$ J de MPS)" […] "quien optimice consumo y no latencia
  debería preferir MPS incluso en HPO".
- **El problema**: si el objetivo es el consumo, en E12 ASHA gasta un 21 % menos
  julios que MPS para resolver la misma búsqueda. La recomendación solo es válida
  si la función objetivo es "muestras procesadas por julio", pero el producto de
  una búsqueda de hiperparámetros no son muestras: es una configuración. Medida
  contra ese producto —y con la Tabla 5.9 en la mano, que le cuesta 4.0 pp en
  E12— el compromiso correcto es "ASHA gasta 21 % menos energía y encuentra una
  configuración 4 pp peor", que es un enunciado distinto del que el documento
  emite. La normalización por muestra, que en ensamble y CV es inocua porque
  todas procesan lo mismo, en HPO se vuelve la métrica equivocada.
- **Qué haría falta**: reformular la conclusión en términos de energía por
  búsqueda completada y de calidad hallada, cruzando §5.4 con la Tabla 5.9;
  reservar samples/J como diagnóstico del mecanismo y no como criterio de
  selección en HPO.

### 10. La columna HPO de las Tablas 5.6–5.8 agrega Ray con el planificador que poda, que la misma sección declara no comparable

- **Gravedad**: mayor
- **Dónde**: p. 64, 69 y 72; `src/table_summary_energy.tex`,
  `src/experiments.tex:279-282` y `688-694`
- **Cita**: regla de agregación: "en la figura de búsqueda de hiperparámetros Ray
  aparece con **un solo planificador por experimento**, el más rápido de los
  cuatro sin compilar". Texto de §5.4: "Los experimentos de HPO exigen una lectura
  aparte, porque allí las estrategias no procesan la misma cantidad de muestras".
- **El problema**: la Tabla 5.6 resalta en verde el $0.62$ de Ray en la columna
  HPO como el mejor de la columna. Si ese valor viene de Ray con ASHA/HyperBand
  —que es lo que la regla de la p. 22 hace para las figuras, y lo que la Fig. 5.9
  confirma (E12: 1.23 = 96.7/78.4, que es la fila ASHA de la Tabla 5.5)—, entonces
  la tabla premia como "mejor energía" a la única fila que hace entre un 20 y un
  30 % menos trabajo, dos párrafos antes de que el texto explique que eso no debe
  compararse. Además la regla está enunciada solo para "la figura", de modo que el
  lector no puede saber qué fila de Ray alimenta las tablas resumen.
- **Qué haría falta**: decir explícitamente qué configuración de Ray entra en las
  columnas HPO de las Tablas 5.6, 5.7 y 5.8; y si es una que poda, quitarle el
  resaltado o marcarlo con una nota al pie que repita la salvedad de trabajo
  desigual.

### 11. El grado de concurrencia efectivo ($k^*$) no se reporta en ninguna parte, y sin él la comparación de VRAM no es interpretable

- **Gravedad**: mayor
- **Dónde**: p. 69–71, `src/experiments.tex:826-832` y `843-848`;
  el estimador está en `src/method.tex:1195-1220`, la métrica se declara en
  `src/method.tex:1249-1254`
- **Cita**: "MPS y Ray necesitan $\approx 2843$ y $\approx 2815$ MB para los 15
  MLP, mientras el Modelo Unificado usa $\approx 624$ MB".
- **El problema**: el estimador de paralelismo elige $k^*$ acotándolo por la VRAM
  disponible y por la RAM del sistema, y §4.7 dice que `max_parallel` se registra
  como métrica. Busqué `max_parallel` en `experiments.tex` y en `appendix.tex`:
  **no aparece en ningún lado**. Entonces el lector no puede saber si en E06 MPS
  ejecutó los quince MLP a la vez o en oleadas de $k^*<15$. Si fueron oleadas, la
  frase citada es falsa (no necesitó 2843 MB "para los 15" sino para $k^*$), el
  pico de VRAM deja de ser una propiedad de la estrategia para ser una
  consecuencia de una decisión del estimador, y la ley $K^{0.70}$ mide el
  comportamiento del estimador y no el de MPS. Lo mismo contamina el *speedup* y
  la energía.
- **Qué haría falta**: agregar $k^*$ y $w^*$ como columnas de las tablas por
  experimento (o una tabla en el apéndice), y decir explícitamente en §5.5 si en
  los quince experimentos $k^*=K$ para las tres estrategias.

### 12. Qué se mide como "pico de VRAM" está subespecificado, y los dos sesgos conocidos apuntan en la misma dirección

- **Gravedad**: mayor
- **Dónde**: p. 68–69, `src/experiments.tex:766-770` y `778-788`
- **Cita**: "lo que se mide como pico del *baseline* no es la huella de un modelo
  aislado sino la marca de agua del proceso completo. Es una cota conservadora,
  no un error".
- **El problema**: el reconocimiento es correcto pero incompleto en dos sentidos.
  (a) El documento no dice si el pico es la memoria **reservada** por el *caching
  allocator* (lo que reporta NVML a nivel de dispositivo, que es lo que
  `method.tex:1221` indica) o la **asignada** (`torch.cuda.max_memory_allocated`).
  Son magnitudes distintas y la diferencia entre ellas depende del patrón de
  asignación, que difiere entre un proceso con $K$ trabajos secuenciales y $K$
  procesos con uno cada uno; sin decirlo, no se sabe si la comparación entre
  estrategias es de la misma magnitud. (b) Si el pico se obtiene del mismo hilo de
  fondo que muestrea NVML, es un **máximo muestreado**, cuyo sesgo hacia abajo
  crece cuanto más corta es la corrida —y las corridas concurrentes son
  sistemáticamente más cortas que el *baseline*, hasta $5.78\times$ en E06—. Ese
  sesgo apunta en la misma dirección que el que el documento sí declara (numerador
  subestimado, denominador inflado): los dos abaratan la concurrencia. No cambia
  el orden entre estrategias, pero sí las magnitudes absolutas ("$2.50\times$",
  "apenas un 4 % por encima").
- **Qué haría falta**: decir qué contador se usa; si es muestreado, reportar el
  intervalo y contrastar contra `torch.cuda.max_memory_reserved()` al final de la
  corrida, que es un máximo exacto y gratuito; y declarar la dirección conjunta de
  los dos sesgos.

### 13. "Es ahí donde la ganancia se agota" es exactamente la inferencia que §5.6 declara prohibida

- **Gravedad**: mayor
- **Dónde**: p. 75, `src/experiments.tex:999-1002`
- **Cita**: "en los grandes todo se apelmaza contra el 90–100 %, y es ahí donde la
  ganancia se agota".
- **El problema**: la sección entera argumenta —correctamente— que la utilización
  de NVML es temporal y no dice cuánto del acelerador se usa en cada instante. De
  eso se sigue que una utilización baja **sí** prueba ociosidad, pero que una
  utilización de 90–100 % **no** prueba que no quede margen: puede haber un
  *kernel* activo todo el tiempo ocupando una fracción mínima de los SMs, que es
  justamente el escenario en el que MPS aporta solapamiento espacial y que
  `prev_concepts.tex:26-34` describe. La frase citada es la única dirección de la
  inferencia que la métrica no habilita, y encima no la sostienen los tiempos: en
  E11 (grande) MPS consigue $1.79\times$, que no es una ganancia agotada.
- **Qué haría falta**: reemplazar la explicación por una basada en el *speedup*
  observado en la clase grande, o decir "en los grandes la ocupación temporal ya
  no deja ver el margen restante" —que es lo que la métrica permite afirmar—.

### 14. La extrapolación "el doble de configuraciones" contradice la ley de escala de la propia sección

- **Gravedad**: menor
- **Dónde**: p. 71, `src/experiments.tex:843-848`, contra `:866-874`
- **Cita**: "En E15, MPS y Ray necesitan $\approx 2447$ y $\approx 2661$ MB contra
  $\approx 1260$ MB del Modelo Unificado, de modo que sobre el mismo dispositivo
  este último admitiría aproximadamente el doble de configuraciones simultáneas".
- **El problema**: dividir la capacidad del dispositivo por el pico actual supone
  que la memoria crece linealmente con el número de configuraciones. Tres páginas
  después la misma sección ajusta $K^{0.70}$ para MPS y $K^{0.19}$ para el Modelo
  Unificado, exponentes que hacen la extrapolación lineal incorrecta —y en el
  sentido que perjudica al propio autor: bajo esos exponentes la ventaja del
  Modelo Unificado sería mucho mayor que $2\times$—.
- **Qué haría falta**: derivar el número de configuraciones desde los exponentes
  ajustados, o presentarlo como una cota grosera diciendo que lo es.

### 15. El $r=0.89$ entre log-energía y log-tiempo es casi una identidad algebraica

- **Gravedad**: menor
- **Dónde**: p. 67, `src/experiments.tex:742-745`
- **Cita**: "el ahorro de energía es casi enteramente el de haber terminado antes,
  lo que explica que el logaritmo de la energía relativa y el del tiempo relativo
  correlacionen a $r = 0.89$".
- **El problema**: $\log E_{rel} = \log P_{rel} + \log T_{rel}$ por definición, y
  la sección acaba de establecer que $\log P_{rel}\approx 0$ con poca varianza. La
  correlación alta no es un hallazgo empírico sino la consecuencia aritmética de
  lo ya dicho. Peor: si la potencia media se calcula como $E/T$ (el documento no
  dice si se mide directamente o se deriva), entonces la Figura 5.10 grafica
  $E_{rel}/T_{rel}$ contra $T_{rel}$, es decir un cociente contra su propio
  denominador —exactamente la trampa de correlación espuria que el autor detecta y
  evita en §5.8 (`experiments.tex:1307-1316`, "regresar $\log(T_{on}/T_{off})$
  contra $\log(T_{off})$ pone la misma medición de los dos lados")—.
- **Qué haría falta**: decir si la potencia media es una media de las lecturas de
  NVML (medición independiente, y entonces la figura es legítima) o el cociente
  $E/T$ (y entonces hay que declarar el artefacto, como se hace en §5.8); y
  presentar el $r=0.89$ como verificación de consistencia, no como evidencia.

### 16. Las barras de error de las Figuras 5.7–5.9, 5.11–5.13 y 5.16–5.19 nunca se definen

- **Gravedad**: menor
- **Dónde**: pp. 65–73; epígrafes de `src/experiments.tex:638-694`, `790-828`,
  `929-946`
- **Cita**: ninguno de los epígrafes de esas figuras menciona las barras; la única
  dispersión definida en todo el capítulo es la banda de la Figura 5.20
  ("$\pm 2$ desviaciones estándar del *baseline*", `:1089`).
- **El problema**: las figuras de barras muestran barras de error visibles (E05 en
  la Fig. 5.7, varias en 5.16 y 5.19) sin decir si son desvío estándar, error
  estándar o rango sobre las tres corridas. Con $n=3$ la diferencia entre sd y se
  es un factor $1.73$, y varias afirmaciones del texto se apoyan en comparar
  barras cercanas.
- **Qué haría falta**: una línea en cada epígrafe, o una convención declarada una
  vez en §5.2 junto a las demás.

### 17. La Tabla 5.9 argumenta contra una dispersión que no reporta, y su explicación de régimen está confundida

- **Gravedad**: menor
- **Dónde**: p. 80–81, `src/experiments.tex:1236-1250`, `src/table_pruning_cost.tex`
- **Cita**: "En E14 y E15 la poda es gratuita: las diferencias no superan la
  dispersión entre corridas del propio FIFO […] Lo que separa a ambos grupos es el
  tamaño del espacio de búsqueda".
- **El problema**: dos cosas. (a) La tabla no tiene columna de dispersión, de modo
  que el criterio con el que se declara gratuita la poda en E14/E15 y costosa en
  E12/E13 no es verificable. (b) La explicación por $K$ descansa en cuatro puntos
  donde $K$ está confundido con el modelo (E12/E13 son ResNet-18 y ResNet-50;
  E14/E15 son SimpleCNN y MobileNetV3-S) y, sobre todo, con el nivel absoluto de
  calidad: el FIFO de E15 alcanza **23.4 %** de *accuracy* en CIFAR-100, una
  búsqueda en la que no hay nada bueno que descartar. Que la poda "no cueste" ahí
  es casi tautológico y no informa sobre un umbral en $K$. La conclusión, sin
  embargo, se eleva a recomendación de diseño ("el umbral de $K$ […] es un
  parámetro que esa extensión debería exponer").
- **Qué haría falta**: agregar la dispersión entre corridas por celda; y o bien
  desconfundir $K$ del modelo con dos experimentos más, o bien reformular la
  explicación como hipótesis ("la redundancia del espacio de búsqueda, que en este
  banco covaría con $K$").

### 18. Imprecisiones técnicas en la explicación del no-determinismo y en el cierre del control de regresión

- **Gravedad**: menor
- **Dónde**: p. 79–80, `src/experiments.tex:1196-1212`
- **Cita**: "Los demás usan precisión mixta y `cudnn.benchmark`, que elige el
  algoritmo de convolución midiendo en tiempo de ejecución y acumula gradientes con
  operaciones atómicas" / "las tres estrategias producen literalmente los mismos
  pesos" / "El Modelo Unificado se aparta de ese valor en $0{,}08$ puntos
  porcentuales".
- **El problema**: (a) `cudnn.benchmark` selecciona algoritmos cronometrándolos;
  no acumula gradientes ni usa atómicas —las atómicas son propiedad de **algunos**
  de los algoritmos que puede elegir (típicamente ciertos *backward-filter*)—, y la
  precisión mixta por sí sola es determinista (el `GradScaler` tiene estado
  determinista). Atribuir el no-determinismo a "precisión mixta y `cudnn.benchmark`"
  mezcla tres cosas: selección variable de algoritmo, atómicas en el algoritmo
  elegido, y reducción en FP16. (b) "Producen literalmente los mismos pesos" es una
  inferencia desde $R^2$, mínimo, máximo y pérdida iguales al décimo decimal, no una
  medición; con los *checkpoints* guardados es un `torch.equal` de verificar.
  (c) $R^2$ no se expresa en puntos porcentuales.
- **Qué haría falta**: reformular la causa como "selección no determinista de
  algoritmos de convolución y reducciones con atómicas"; verificar la igualdad de
  pesos o decir "indistinguibles en las métricas registradas"; y expresar el
  apartamiento del $R^2$ en su escala.

### 19. El protocolo de semillas de las tres repeticiones nunca se declara

- **Gravedad**: menor
- **Dónde**: p. 76–77, `src/experiments.tex:1085-1096`; el protocolo está en
  `src/experiments.tex:52-54` ("Cada combinación se ejecutó de forma independiente
  tres veces y se reporta la media")
- **El problema**: la banda de §5.7 es toda la vara de medición de la sección, y su
  significado cambia por completo según si las tres repeticiones comparten semilla
  —en cuyo caso la banda mide no-determinismo de hardware— o usan semillas
  distintas —en cuyo caso mide además varianza de inicialización, que no es
  degradación—. El documento define la semilla como parámetro del *job*
  (`method.tex:29`) pero nunca dice qué hace entre repeticiones ni si el *baseline*
  y las estrategias comparten el conjunto de semillas. Sin eso, la afirmación
  "cuánto varía el propio *baseline* entre repeticiones de la misma configuración"
  es ambigua.
- **Qué haría falta**: una oración en §5.1 o §5.7 diciendo si las semillas se fijan
  o se varían entre repeticiones, y si la $i$-ésima repetición de cada estrategia
  usa la misma semilla que la $i$-ésima del *baseline*.

### 20. Detalles menores de redacción técnica

- **Gravedad**: menor
- **Dónde**: `src/experiments.tex:871-872`; p. 71
- **Cita**: "comparten parte de la memoria ---el contexto CUDA en MPS, los pesos
  del *dataset* en ambos---".
- **El problema**: un *dataset* no tiene pesos. Se entiende que se refiere a los
  tensores de datos residentes, pero tal como está dice otra cosa.
- **Qué haría falta**: "los tensores del *dataset*" o "los datos residentes".

## Preguntas de defensa

1. **En la clase de modelos grandes la potencia relativa es $0.99$–$1.00\times$
   para las tres estrategias a la vez, y solo en los pequeños se separa hasta
   $1.46\times$. ¿Cómo descarta usted que ese patrón sea el límite de 70 W de la
   T4 y no una propiedad de la concurrencia? ¿Tiene los relojes de SM o los
   `throttle reasons` de esas corridas? Si la placa estaba en su tope, ¿qué queda
   de la conclusión "concurrir no hace que la placa tire más" en un acelerador con
   otra envolvente?

2. **¿A qué frecuencia muestreó la potencia, y cuántas muestras independientes
   entran en la integral de una corrida de E05, que dura 28 segundos?** Con esa
   frecuencia, ¿cuál es la cota del error de $\sum P_i \Delta t_i$, y cómo se
   compara con el $\pm 5$ % que la sección usa como criterio para decir que 28 de
   45 combinaciones no se separan de la potencia secuencial?

3. **En la Figura 5.20 las cinco celdas marcadas están todas por debajo del cero,
   y en la 5.21 las siete están todas por encima.** Doce de doce apartamientos
   detectables apuntan a peor calidad. Usted escribe que "el apartamiento tampoco
   tiene signo, que es lo que distingue el ruido de una degradación". Aplicando su
   propio criterio a esas doce celdas, ¿cómo sostiene la invariancia? ¿Y qué
   diferencia mínima podía detectar en E13, donde la banda es de $\pm 6{,}7$ puntos?

4. **El apéndice demuestra que el DataLoader compartido correlaciona perfectamente
   el orden y el aumento entre los miembros de un ensamble, que el signo del efecto
   sobre el comité no es ambiguo, y que ninguna medición del Capítulo 5 lo detecta.
   El $5.78\times$ de E06 sale precisamente de ese mecanismo.** ¿Por qué §5.7, cuyo
   objetivo declarado es descartar que los números anteriores midan "un atajo", no
   menciona el único atajo que el propio trabajo demuestra que existe? ¿Cuánto
   costaría evaluar el comité agregado sobre los seis ensambles?

5. **El texto dice que en ensamble MPS ocupa el 62 % y en validación cruzada el
   68 %; la Tabla 5.8, citada dos párrafos antes, dice 76.7 y 72.7 —incluso al
   revés—.** ¿Sobre qué estadístico está cada número? Y en §5.6, ¿por qué la
   ocupación del *baseline* en la clase pequeña es 20 % en la p. 72 y "alrededor de
   un 25 %" en la p. 75, y por qué "el techo en E10 con un 60 %" si la Figura 5.19
   muestra el *baseline* de E13 en 62.7 %?

6. **¿Cuánto valió $k^*$ (`max_parallel`) en cada experimento y para cada
   estrategia?** La métrica se registra según §4.7 pero no aparece en ninguna tabla.
   Si en E06 MPS corrió los quince MLP en oleadas y no simultáneamente, ¿qué
   significa exactamente "MPS necesita 2843 MB para los 15 MLP", y qué mide entonces
   el exponente $K^{0.70}$: el comportamiento de MPS o el de su estimador de
   paralelismo?

7. **En §5.8 usted reporta $F(3,52)=1.60$, $p=0.20$, intervalos que se solapan y
   distingue "no muestran que dependa" de "muestran que no depende".** ¿Por qué ese
   estándar no se aplica a los exponentes $K^{0.52}$ y $K^{0.54}$, que se declaran
   coincidentes sin un error estándar? ¿Qué pasa con el $K^{0.52}$ si se quita E06,
   el único punto con $K>9$?

---

# J08 — informe completo

# Capítulo 5, §5.8–§5.11 (pp. 80–94) — revisión

## Veredicto

El tramo es el más maduro del capítulo en cuanto a autocrítica: §5.8 se anticipa
al artefacto de regresión del eje horizontal, distingue "no mostramos que
dependa" de "mostramos que no depende", y declara el confundido entre
`+compile` y `−streams`; §5.9 reporta un resultado negativo (pérdida fusionada)
con su mecanismo y acota qué sostiene el resultado de *streams*. Lo que lo frena
son tres cosas concretas y verificables: (1) el costo de compilación —la
magnitud central de §5.8— nunca se mide, solo se infiere de la ordenada de un
ajuste log–log cuya forma funcional contradice el mecanismo que se le atribuye;
(2) §5.9 lee su propia tabla en modo acumulado y en modo marginal
indistintamente, lo que invierte el signo del hallazgo en E06 respecto de lo que
§5.8 afirma sobre la misma medición; y (3) el párrafo que la síntesis declara
"la observación que motiva esta sección" se apoya en cuatro números que no
coinciden con ninguna de las dos tablas de resumen, sobre una población de
"once experimentos" que el capítulo no define, y cita una figura que en el PDF
no muestra lo que el texto y su propio epígrafe dicen que muestra.

## Fortalezas

- **El reparo del eje horizontal (p. 82, `src/experiments.tex:1302-1312`)** está
  bien visto y bien resuelto: regresar $\log(T_{on}/T_{off})$ contra
  $\log(T_{off})$ sería un artefacto de ruido compartido, y usar el *baseline*
  secuencial como predictor más la comprobación descartando las quince filas
  secuenciales es exactamente el control que corresponde. Es de lo mejor del
  capítulo.
- **La distinción inferencial de p. 82**: "los datos *no muestran* que la tasa
  de amortización dependa de la estrategia, que no es lo mismo que mostrar que
  no depende", con el ancho de lo que el banco puede descartar. Muy pocas
  tesinas escriben esto.
- **El resultado negativo de la pérdida fusionada (p. 84-85)** se reporta como
  negativo, con su magnitud, su contradicción interna en E12, y una explicación
  dimensionalmente correcta (costo de *dispatch* de decenas de µs frente a pasos
  de ms). No se lo maquilla.
- **La precisión sobre los *streams* (p. 88, `:1612-1620`)**: se reconoce que
  1.47× es compatible con solapamiento pero también con menos burbujas entre
  lanzamientos, y que no hay traza de *kernels* que lo distinga. Es la salvedad
  correcta.
- **La lectura por columnas de la Tabla 5.11 (p. 90)**: señalar que la mediana
  es el estadístico que peor describe al Modelo Unificado, y que su rango de
  energía es más ancho que el de MPS y Ray juntos, es honesto y es lo que el
  dato dice.
- **La guía acierta en el punto donde sería más fácil errar**: en HPO recomienda
  MPS "por energía por muestra" y no por la energía total, que es donde Ray
  aparece mejor (0.62 en `table_summary_energy.tex`) solo porque poda. La
  distinción está sostenida en §5.4 (115.2 vs 96.7 samples/J en E12).

## Objeciones

### 1. El párrafo central de la síntesis no se puede verificar contra ninguna tabla, y la figura que invoca no muestra lo que dice

- **Gravedad**: bloqueante
- **Dónde**: p. 91; `src/experiments.tex:1759-1770` y el epígrafe de
  `:1748-1755`
- **Cita**: "Sobre los once experimentos del banco su pico mediano es $1.14\times$
  el del *baseline* y en ninguno pasa de $1.47\times$, contra medianas de
  $2.07\times$ en MPS y $2.20\times$ en Ray que llegan hasta $4.7\times$ en los
  dos casos: la Figura 5.27 muestra que esa concentración sobre el $1\times$ de
  memoria es sistemática en las tres clases de tamaño".
- **El problema**: tres defectos superpuestos en la oración que el propio texto
  llama "la que motiva esta sección".
  1. **Los cuatro números no están en ninguna tabla.** La Tabla 5.11 (p. 89) da
     medianas de 1.06 [0.68–1.82] para el Modelo Unificado, 1.92 [1.21–4.73]
     para MPS y 2.13 [1.40–4.69] para Ray (mejor plan.) / 2.63 [2.16–3.83] para
     Ray FIFO. La Tabla 5.7 (`table_summary_vram.tex`) da medias geométricas de
     1.11 / 1.99 / 2.28. El texto dice 1.14 / 2.07 / 2.20. Ninguno de los tres
     juegos coincide, y el lector no tiene con qué reconstruirlos.
  2. **"Los once experimentos del banco" no está definido en ninguna parte.**
     La expresión aparece tres veces (`:747`, `:995`, `:1761`) y la convención
     de §5.2.1 dice exactamente lo contrario: "Las cinco dimensiones cubren los
     mismos quince experimentos, E01--E15... Hay tres apartamientos y **ninguno
     es tácito**" (`:242-244`), y los tres que enumera no incluyen éste. Peor:
     la misma oración toma el máximo ($4.7\times$) de la Tabla 5.11, que es
     sobre los quince, y lo compara contra una mediana sobre once. Y "en ninguno
     pasa de $1.47\times$" es incompatible con el rango [0.68, **1.82**] que la
     Tabla 5.11 reporta para esa misma estrategia dos páginas antes.
  3. **La Figura 5.27 impresa es un único panel con "(n=15)"**, sin separación
     por clase de tamaño (verificado en `figs/workload_nocompile/energy_vs_vram.png`
     y en el PDF, p. 91), mientras el epígrafe promete "un panel por clase de
     tamaño y los mismos ejes en los tres" y el texto afirma que la
     concentración "es sistemática en las tres clases de tamaño". La afirmación
     no tiene respaldo en la figura que la cita, y la figura contradice al texto
     en la población ($n=15$ vs "los once").
- **Qué haría falta**: recalcular el párrafo sobre E01–E15 y contra la Tabla
  5.11, o —si hay razón para excluir cuatro experimentos— nombrarlos, decir por
  qué, y agregar el apartamiento a la lista de §5.2.1. Y reemplazar el PNG por
  la versión de tres paneles que el epígrafe describe, o reescribir epígrafe y
  texto para lo que el panel único efectivamente muestra.

### 2. El costo de compilación nunca se mide: toda §5.8 lo infiere de una ordenada

- **Gravedad**: mayor
- **Dónde**: pp. 81-84, toda la sección; en particular `:1313-1320` y
  `:1296-1300`
- **Cita**: "El costo de `torch.compile` es un *warm-up*: trazar el grafo,
  generar los *kernels* y compilarlos" / "se lee como el punto de equilibrio:
  268 s en el Modelo Unificado contra 1008 s en el secuencial, 1322 s en Ray y
  1325 s en MPS."
- **El problema**: una sección entera sobre un costo fijo que en ningún momento
  se cronometra. No hay un solo segundo de compilación reportado en la tesina
  (`grep warm-up` sobre `src/*.tex` da solo menciones cualitativas), pese a que
  la medición es trivial y está disponible en los propios datos: en E07 el
  ejecutor **secuencial** pasa de 105 s a 210 s al compilar
  (`table_base_cv.tex`), lo que acota el *warm-up* en ~35 s por *job* para ese
  modelo. De esto se siguen tres consecuencias:
  - **La forma funcional contradice el mecanismo.** Si compilar es un costo fijo
    $C$ más una aceleración por paso $r$, entonces
    $T_{on} = C + r\,T_{off}$ y el cociente es $C/T_{off} + r$: una hipérbola
    con asíntota en $r$, no una recta en log–log. El ajuste $T^{-0.20}$ dice que
    el cociente sigue cayendo sin límite con la duración, lo que es
    físicamente falso: en el límite de corridas largas el cociente tiene que
    tender a la ganancia en régimen estacionario. Los puntos de equilibrio son
    entonces extrapolaciones de un modelo mal especificado respecto del
    mecanismo que la misma sección postula.
  - **No se distingue compilación fría de recompilaciones por cambio de forma.**
    La única mención (`:1371-1373`, "la presencia de XLM-RoBERTa ... provoca
    recompilaciones durante el *warm-up*") es una afirmación sin instrumento:
    no hay conteo de recompilaciones (`torch._dynamo.utils.counters`,
    `TORCH_LOGS=recompiles`) ni verificación de si se toca
    `cache_size_limit` y se cae a *eager*.
  - **No se declara qué pasa con la caché de Inductor entre repeticiones.** Cada
    celda se corre tres veces y se reporta la media (`:56-57`). Si la caché de
    grafos de TorchInductor persiste entre corridas —que es el comportamiento
    por defecto—, la media mezcla una compilación fría con dos tibias y
    subestima $C$; y lo hace de manera **asimétrica entre estrategias**, porque
    bajo MPS y Ray los $K$ procesos compilan el mismo modelo y comparten
    entrada de caché, mientras el Modelo Unificado compila un grafo distinto
    (el fusionado). Los puntos de equilibrio dependen de esto.
- **Qué haría falta**: instrumentar el tiempo de la primera iteración (o
  `torch._dynamo` + tiempo hasta régimen estacionario) y reportar $C$ por
  estrategia y por experimento; declarar si se limpió `TORCHINDUCTOR_CACHE_DIR`
  entre repeticiones; ajustar el modelo $T_{on} = C + r\,T_{off}$, del que el
  punto de equilibrio sale como $C/(1-r)$ con su intervalo, y contrastarlo con
  el $C$ medido.

### 3. El mecanismo declarado no explica la posición del ejecutor secuencial, y los datos lo contradicen

- **Gravedad**: mayor
- **Dónde**: p. 82, `src/experiments.tex:1315-1320`; puntos de equilibrio en
  `:1299-1300`
- **Cita**: "En MPS y Ray cada trabajo vive en su propio proceso y compila su
  propio modelo, de modo que ese costo se paga $K$ veces y se amortiza sobre
  $1/K$ del trabajo."
- **El problema**: el ejecutor secuencial **también** compila $K$ veces —un
  modelo por *job*, uno tras otro— de modo que el mecanismo tal como está
  escrito no distingue secuencial de MPS/Ray. Sin embargo el ajuste le asigna
  1008 s contra 1322/1325 s, y el texto no lo comenta. Peor: bajo el propio
  modelo de la sección, el cociente entre puntos de equilibrio de una estrategia
  concurrente y del secuencial es el cociente de costos de compilación
  *efectivos en tiempo de pared*, $C_{\text{conc}}/C_{\text{seq}}$; los números
  dan $1325/1008 = 1.31$. Es decir: los datos dicen que las $K$ compilaciones
  concurrentes cuestan un 31 % más que una sola, no $K$ veces más. La
  explicación plausible —contención de CPU entre los procesos de compilación,
  que es tarea de *host* y no de GPU— no aparece, y si es la correcta entonces
  el resultado depende del número de núcleos de la instancia, que §5.1 no
  informa (da el reloj del Xeon, `:31`, pero no la cantidad de vCPU).
- **Qué haría falta**: enunciar el mecanismo en términos de tiempo de pared
  ($C$ efectivo bajo concurrencia) y no de número de invocaciones; explicar la
  posición del secuencial; y declarar los vCPU de las dos instancias, porque el
  costo medido de compilación para las estrategias multiproceso es una
  propiedad del *host* tanto como de la estrategia.

### 4. §5.9 lee su propia tabla como si fuera marginal cuando es acumulada, e invierte el signo de E06 respecto de §5.8

- **Gravedad**: mayor
- **Dónde**: p. 88, `src/experiments.tex:1622-1631`; Tabla 5.10 (p. 86)
- **Cita**: "En E12 aporta $1.12\times$ y en E06 $1.41\times$, por debajo del
  $1.60\times$ que allí logran los *streams*."
- **El problema**: la columna *Spd* de la Tabla 5.10 es acumulada contra
  *Baseline*, y las dos ramas cuelgan de *Vmap*. El aporte marginal de
  `compile` es su fila dividida por la de *Vmap*. En E06: *Vmap* rinde
  $1.58\times$ y *Compile* $1.41\times$, de modo que agregar la compilación
  **cuesta** un 11 % (14.3 s contra 12.9 s en la propia tabla). Decir que "en
  E06 aporta $1.41\times$" no es una imprecisión de redacción: invierte el
  signo del hallazgo, y lo invierte **contra lo que la tesina afirma catorce
  páginas antes** —p. 83, `:1350`: "compilar ... cuesta un 11.4 % en E06"—
  sobre exactamente la misma medición. Lo mismo, en el otro sentido, con E12:
  el aporte marginal es $1.12/0.97 = +15\,\%$, no $1.12\times$. La sección se
  titula "el aporte de cada componente" y es la única que puede sostener
  atribuciones causales por extensión; leerla mal es leer mal el resultado.
- **Qué haría falta**: agregar a la Tabla 5.10 una columna de *speedup*
  marginal respecto de la configuración padre (o reportar el aporte de cada
  arista del árbol de la Fig. 5.25, que es lo que la ablación mide), y
  reescribir el párrafo de `torch.compile` en esos términos.

### 5. Las tres "leyes de escala" son el resultado central declarado y son las peor documentadas del capítulo

- **Gravedad**: mayor
- **Dónde**: p. 89, `src/experiments.tex:1643-1670`
- **Cita**: "Las tres leyes juntas son el resultado central de esta evaluación."
- **El problema**: cuatro cosas.
  1. **Ningún exponente lleva $R^2$, intervalo ni $n$.** Los ajustes están en
     §5.3 y §5.5 y allí tampoco (`grep R^2` sobre `experiments.tex` da solo
     `:997`, `:1291`, `:1311`, ninguno de las leyes). El contraste interno es
     demoledor: §5.6 se niega a llamar "ley" al ajuste de utilización porque
     sus correlaciones son de $-0.32$ a $-0.40$ sobre quince puntos (`:1023-1027`),
     es decir aplica un criterio estadístico que a las tres leyes que sí
     conserva no se les exige.
  2. **$K$ no está aislado en el ajuste pooled.** El texto dice "La que el banco
     aísla es $K$" y acto seguido "La Figura 5.2 lo ajusta sobre los quince".
     Lo que el banco aísla son **tres pares** (E05/E06, E01/E02, E03/E04); el
     ajuste sobre los quince no aísla nada, porque en esta grilla $K$ está
     correlacionado con el tamaño del modelo por construcción ($\bar K = 7.5$ en
     pequeños, 4.8 en medianos, 4.5 en grandes; el $K$ máximo es el MLP y el
     mínimo el ResNet-50). El exponente $K^{0.54}$ mezcla entonces "escala con
     $K$" con "le va mejor en modelos chicos", que es un efecto que el propio
     capítulo establece por separado (`:161-168`).
  3. **La minitabla mezcla convenciones de signo sin decirlo**: "Tiempo" y
     "Energía" son exponentes de *ganancia* (mayor es mejor: $K^{0.52}$ es
     eficiencia, cf. `:625`) y "Memoria" es de *costo* (mayor es peor). Quien
     lea las tres columnas con la misma orientación concluye lo contrario de lo
     que el texto argumenta.
  4. Va sin `\caption` ni número, siendo el resultado central.
- **Qué haría falta**: reportar los seis exponentes con IC y $R^2$ y el $n$ del
  ajuste; declarar la confusión $K$–tamaño y, si se sostiene el ajuste pooled,
  controlar por clase de tamaño o restringir la afirmación de aislamiento a los
  tres pares; rotular la dirección de cada columna; convertirla en tabla
  numerada.

### 6. El confundido `+compile` / `−streams` se declara en §5.8 y se abandona en §5.10 y §5.11, que son donde se emite la recomendación

- **Gravedad**: mayor
- **Dónde**: declarado en p. 82-83 (`:1335-1341`); ignorado en p. 90
  (`:1712-1717`) y p. 93 (`:1844-1847`)
- **Cita**: (p. 82) "en las corridas de T4 los dos están completamente
  confundidos: no hay ninguna celda con *streams* apagados y compilación
  apagada que permita separarlos" — (p. 90) "Compilar da vuelta la tabla... El
  mecanismo es el de §5.8: el *warm-up* se paga una vez sobre el grafo fusionado
  y $K$ veces cuando cada trabajo compila en su propio proceso."
- **El problema**: la cota que ofrece §5.8 cubre **4 de 15** experimentos (E01,
  E06, E12, E15), **en otra GPU** (L4) y **con la compilación apagada de los dos
  lados** —la única comparación que la ablación permite, porque *streams* y
  *compile* son mutuamente excluyentes por diseño (`method.tex:962-969`)—. Es
  decir: no hay ninguna celda, en ninguna campaña, que mida *streams* con
  compilación encendida. Quedan sin acotar los once restantes, entre ellos
  **todos los modelos grandes y toda la validación cruzada**, que es
  precisamente donde §5.8 (p. 83) sitúa la mayor ventaja de compilar en el
  Modelo Unificado ($0.68$ de mediana en grandes) y de donde salen los E09, E10
  y E11 compilados que ganan en `table_base_cv.tex`. La conclusión de §5.10
  —"con compilación recomienda el Modelo Unificado por las cuatro dimensiones
  juntas"— y el régimen "medianos" de §5.11 heredan el confundido sin
  mencionarlo.
- **Qué haría falta**: correr sobre T4 la celda faltante (Modelo Unificado sin
  *streams* y sin compilación) en al menos un experimento por clase de tamaño y
  por tipo de carga, o arrastrar explícitamente la salvedad a §5.10 y §5.11 y
  formularlas como "la rama *compile* completa" en vez de "compilar".

### 7. Los puntos de equilibrio se reportan con precisión que el ajuste no tiene, y no se dice de qué modelo salen

- **Gravedad**: mayor
- **Dónde**: p. 81 (clave de la Fig. 5.24) y p. 82, `:1296-1300`
- **Cita**: "Lo que sí queda establecido, porque se separa con holgura, es el
  desplazamiento vertical de las rectas ---el tamaño del costo fijo---, y se lee
  como el punto de equilibrio: 268 s ... 1008 s ... 1322 s ... 1325 s."
- **El problema**: (a) "se separa con holgura" es la única justificación; el
  desplazamiento vertical —que es lo que sostiene toda la sección— no lleva ni
  test ni intervalo, mientras que la diferencia de pendientes, que es lo que se
  *descarta*, sí lleva su $F(3,52)$. Está invertido el rigor: se testea lo que
  se abandona y se afirma sin testear lo que se conserva. (b) 1322 s (Ray)
  contra 1325 s (MPS) es precisión espuria: tres segundos sobre un ajuste con
  $R^2 = 0.54$ y quince puntos por recta. (c) El epígrafe dice que las cuatro
  rectas son "copias desplazadas" de la ley común (o sea, paralelas) pero el
  cuerpo reporta cuatro pendientes propias de $-0.14$ a $-0.26$; no se dice
  cuál de los dos modelos está dibujado ni cuál produjo los cuatro cruces de la
  clave. Si salieron de las pendientes individuales, salieron del modelo que el
  propio texto declara no sostenido por los datos. (d) El $F$ se calcula sobre
  60 celdas, pero hay **15 valores distintos del predictor**, cada uno repetido
  cuatro veces; los residuos están agrupados por experimento y los errores
  estándar de OLS los tratan como independientes, lo que infla la potencia
  aparente justo en el contraste que se usa para aceptar un nulo.
- **Qué haría falta**: intervalos de confianza para los cuatro cruces
  (*bootstrap* por experimento); errores estándar agrupados por experimento o
  un modelo con experimento como efecto aleatorio; y decir explícitamente si la
  clave reporta el modelo de pendiente común o el de pendientes libres.

### 8. Los regímenes de §5.11 no son una partición y dos de ellos se contradicen sobre los mismos experimentos

- **Gravedad**: mayor
- **Dónde**: pp. 92-93, `src/experiments.tex:1835-1868`
- **Cita**: "Modelos pequeños con $K$ grande. Es el único régimen donde una
  estrategia gana todas las dimensiones a la vez" / "Modelos grandes. MPS es la
  elección" / "HPO. Conviene Ray".
- **El problema**: los cuatro regímenes se solapan y no hay regla de desempate.
  E15 (MobileNetV3-S, pequeño, $K=9$) cae en "pequeños con $K$ grande" → Modelo
  Unificado, y también en "HPO" → Ray. E13 (ResNet-50, $K=6$) cae en "grandes"
  → MPS y en "HPO" → Ray. Nada dice cuál gana. Además ninguna categoría tiene
  umbral: "$K$ grande" no se define (¿desde 5? ¿desde 9? E07 y E08 tienen $K=3$
  y E14 $K=8$), y las clases de tamaño son las etiquetas de la Tabla 5.1, que
  nunca se definen por parámetros ni por FLOPs. El propio §5.8 (p. 83) advierte
  que la clase de tamaño **no es** la variable que gobierna: "La clase de tamaño
  no es la duración ---en este banco correlacionan apenas, con un $\rho$ de
  Spearman de 0.50---", y sin embargo la guía se escribe sobre la clase de
  tamaño y trata "si se compila" como dato exógeno (p. 93: "la decisión se
  reduce a si se compila"), cuando §5.8 acaba de establecer que compilar
  conviene o no según la duración cruce los ~270 s o los ~1300 s. La guía no
  traslada ese umbral, que es el único criterio verificable que el capítulo
  produjo.
- **Qué haría falta**: definir los regímenes por umbrales verificables antes de
  correr nada (parámetros o FLOPs para el tamaño, un $K$ mínimo, y la duración
  estimada del *job* frente al punto de equilibrio de §5.8), ordenarlos por
  prioridad para que sean una partición, e incorporar la decisión de compilar
  como paso de la guía en lugar de como condición previa.

### 9. El régimen "modelos grandes" se enuncia y se refuta a sí mismo en tres oraciones

- **Gravedad**: mayor
- **Dónde**: p. 93, `src/experiments.tex:1851-1856`
- **Cita**: "MPS es la elección, y el Modelo Unificado deja de serlo por una
  razón que puede anticiparse antes de correr nada... En E11, con cinco pliegues
  y compilación, lo revierte y supera a MPS, de modo que el criterio de elección
  no es el tamaño del modelo sino el producto entre tamaño y $K$."
- **El problema**: el párrafo recomienda MPS, muestra el contraejemplo (E11:
  Modelo Unificado compilado $2.29\times$ contra $2.14\times$ de MPS,
  `table_base_cv.tex`) y concluye que el criterio del rótulo del régimen es el
  equivocado, todo sin corregir la recomendación. Y "el producto entre tamaño y
  $K$" se introduce acá por primera vez, sobre dos puntos (E03 con $K=2$ pierde,
  E11 con $K=5$ gana), sin ajuste, sin umbral y sin figura: es exactamente el
  tipo de afirmación que el resto del capítulo se ocupa de medir antes de
  enunciar. Nótese además que "tamaño $\times K$" es, en primera aproximación,
  trabajo total, es decir duración —la variable de §5.8—, de modo que hay una
  hipótesis medible que no se midió.
- **Qué haría falta**: o bien ajustar el *speedup* contra el producto propuesto
  y reportarlo como se reportan las otras leyes, o bien reformular el régimen
  ("modelos grandes con $K\le2$: MPS; con $K\ge5$ y compilación: Modelo
  Unificado") con los cuatro experimentos grandes a la vista.

### 10. Dos afirmaciones técnicas incorrectas sobre MPS, en el mismo párrafo y mutuamente contradictorias

- **Gravedad**: mayor
- **Dónde**: p. 92, `src/experiments.tex:1790-1792` y `:1814-1817`
- **Cita**: "MPS requiere una GPU NVIDIA de arquitectura Volta o posterior" /
  "Bajo MPS todos los clientes comparten un mismo contexto de cómputo, así que
  un acceso a memoria inválido o un *timeout* de *kernel* en cualquiera puede
  terminar forzosamente a todos."
- **El problema**: (a) CUDA MPS no requiere Volta: existe desde Kepler. Lo que
  Volta introduce es el espacio de direcciones aislado por cliente, el límite de
  48 clientes y el *scheduling* por hardware; el requisito real de MPS es
  cómputo 3.5+. (b) Y precisamente porque la T4 es Turing (o sea, MPS "de
  Volta"), la segunda afirmación es la semántica **pre**-Volta: con MPS de Volta
  cada cliente tiene su propio espacio de direcciones y los fallos fatales
  quedan contenidos en el cliente que los provocó, salvo los que tumban al
  servidor. Las dos oraciones no pueden ser ciertas a la vez: si se exige Volta,
  se obtiene el aislamiento que el párrafo niega. Esto importa porque el
  argumento de aislamiento ante fallos es una de las tres "dimensiones que la
  tabla no captura" con que se cierra la síntesis, y ordena a las estrategias.
- **Qué haría falta**: corregir el requisito (MPS desde Kepler; Volta+ para
  aislamiento de direcciones, 48 clientes y contención de fallos) y reescribir
  el argumento de aislamiento con la semántica que corresponde al hardware
  usado, que degrada la objeción contra MPS pero no la elimina (el servidor
  sigue siendo punto único de falla).

### 11. Las tres cuotas de varianza de §5.8 no son una descomposición

- **Gravedad**: mayor
- **Dónde**: p. 81, `src/experiments.tex:1269-1272`
- **Cita**: "la duración del experimento explica el 54 % de la varianza del
  cociente en escala logarítmica, contra un 25 % del tamaño del modelo y un
  17 % de la estrategia."
- **El problema**: los tres predictores no son ortogonales —la propia sección
  informa que tamaño y duración correlacionan a $\rho=0.50$ (`:1379-1381`)— de
  modo que sus $R^2$ univariados no se suman ni se comparan como participaciones.
  Que den 96 % refuerza la lectura de partición, que es justamente la que no
  corresponde: un modelo conjunto con esos tres factores no puede explicar el
  96 % de una nube que en la Fig. 5.24 va de $0.5\times$ a $2.85\times$. No se
  dice qué método produjo los tres números (¿$R^2$ univariados? ¿sumas de
  cuadrados de tipo I, que dependen del orden?), y de eso depende toda la
  decisión de organizar la sección alrededor de la duración.
- **Qué haría falta**: declarar el método y, si son univariados, decirlo con esas
  palabras; o usar una medida de importancia relativa que sí reparta (LMG,
  $R^2$ parcial) y reportar el $R^2$ del modelo conjunto.

### 12. La condición de aplicabilidad de los *streams* descansa en un mecanismo no medido y en un contraste de dos experimentos

- **Gravedad**: mayor
- **Dónde**: p. 88, `src/experiments.tex:1584-1610`
- **Cita**: "E16 opera al 30 % con un cuello de botella en la carga de datos, y
  solapar *kernels* no repara una limitación externa a la GPU" / "sugiere que la
  ganancia reportada aquí no es específica de esta reimplementación, sino que
  estaba disponible en el planteo original y quedó sin explotar."
- **El problema**: el "cuello de botella en la carga de datos" de E16 es la
  única evidencia que separa a E16 de E17 y por lo tanto la que define cuándo
  sirven los *streams*, y no está medido en ninguna parte del capítulo: no hay
  tiempo de espera del *loader*, ni *throughput* del *loader*, ni ocupación de
  los *workers*. Es una explicación plausible sobre dos experimentos que
  difieren en arquitecturas, *datasets*, tamaños de *batch* y presupuestos de
  épocas; hay al menos otra candidata inmediata (los tres modelos de E16 son
  secuencialmente dependientes del mismo dispositivo con *kernels* que sí lo
  llenan, o que el CBAM/atención de E17 dejan huecos que E16 no tiene). Sobre
  esa base —$n=2$ corridas, un experimento— se emite además un juicio sobre el
  trabajo de referencia ("estaba disponible en el planteo original y quedó sin
  explotar"), con la agravante de que la reimplementación omite el *Model
  Separator*, y en E17 justamente XLM-RoBERTa termina a mitad de corrida
  (`:216-222`), que es donde esa omisión más pesa.
- **Qué haría falta**: medir la fracción de tiempo que el paso de entrenamiento
  espera datos en E16 (basta un contador alrededor del `next()` del *loader*, o
  correr E16 con los datos precargados en VRAM) y, con eso, sostener o descartar
  la explicación. El juicio sobre UnifiedNN debería condicionarse explícitamente
  a esa medición.

### 13. La ablación no puede identificar la interacción vmap × compile, que es donde está el signo que se discute

- **Gravedad**: menor
- **Dónde**: p. 85 (Fig. 5.25) y p. 86 (Tabla 5.10)
- **Cita**: "Cada fila subsiguiente agrega un componente al anterior, siguiendo
  la estructura de árbol que muestra la Figura 5.25."
- **El problema**: el árbol no tiene arista *Baseline* → *Compile* ni *Baseline*
  → *Streams*, de modo que todo lo que se dice de la compilación está
  condicionado a `vmap` activo. Esto importa exactamente donde el resultado es
  raro: en E06 la vectorización rinde $1.58\times$ y la compilación encima
  **quita** un 11 %, lo que admite la lectura de que Inductor rinde peor sobre
  el grafo por lotes que produce `vmap` —una interacción— y no de que compilar
  sea malo en E06. Sin la rama sin `vmap` no se puede distinguir. Con seis
  configuraciones ya corridas, agregar dos filas es barato.
- **Qué haría falta**: agregar *Baseline* + *Compile* (y *Baseline* + *Streams*)
  al menos en E06 y E15, que son los dos extremos del efecto.

### 14. Lo que el Modelo Unificado comparte —contexto CUDA y *loader*— nunca se abla, y es a lo que la guía atribuye todo

- **Gravedad**: menor
- **Dónde**: §5.9 completa (pp. 84-88) frente a p. 93, `:1869-1875`
- **Cita**: "ninguna depende del tamaño del modelo por sí solo, sino de cuánto
  trabajo hay para repartir entre los sub-modelos de un grupo y de cuánto de ese
  trabajo puede compartirse ---el contexto CUDA, el *loader*, el grafo
  compilado---."
- **El problema**: de los tres recursos compartidos que la guía nombra como
  explicación unificadora, la ablación mide **uno** (el grafo compilado). El
  contexto CUDA único y el *loader* compartido son parte de la configuración
  *Baseline* del árbol y por lo tanto nunca varían: no hay ninguna medición que
  reparta entre ellos el $1.06\times$ de memoria de la Tabla 5.11, que es el
  mejor resultado de la tesina. La atribución de §5.5 ("al no replicar el
  contexto CUDA por proceso ---varios cientos de MB cada uno--- ni duplicar los
  búferes del DataLoader", `:816-819`) es razonable pero no está separada, y la
  guía la usa como si lo estuviera.
- **Qué haría falta**: o bien una medición que separe los dos términos (el
  contexto se puede acotar con `nvidia-smi` sobre un proceso que solo
  inicializa CUDA; el *loader*, corriendo el Modelo Unificado con un *loader*
  por sub-modelo), o bien decir en la guía que la partición entre esos tres
  términos no está medida.

### 15. La proyección de "veinticuatro grupos" ignora el recurso que el propio capítulo señala como limitante

- **Gravedad**: menor
- **Dónde**: p. 91, `src/experiments.tex:1772-1780`
- **Cita**: "entrarían veinticuatro grupos como ese en los 15.4 GB de la T4,
  contra cinco con MPS o con Ray... la contención de SM y de ancho de banda
  reduciría esa cifra".
- **El problema**: la salvedad cubre la contención en la GPU pero no el
  *host*: veinticuatro grupos de quince MLP son veinticuatro *loaders* con sus
  *workers*, y el capítulo acaba de atribuir el mal desempeño de E16 a un cuello
  de botella en la carga de datos (`:1597`) y de mostrar que en el régimen de
  modelos pequeños la GPU está ociosa el 75 % del tiempo. Si el recurso que ata
  es el *host*, la aritmética sobre VRAM no dice cuántos grupos entran. (Además,
  "cinco con MPS" son 75 procesos cliente, por encima del límite de 48 clientes
  de MPS en Volta+.) El argumento de "cuánto más entra en el mismo acelerador"
  es el que cierra la síntesis, y la corrección que falta puede ser mayor que la
  que se declara.
- **Qué haría falta**: acotar la proyección con el presupuesto de *workers* y de
  RAM del *host* —que el estimador de `method.tex:1206-1216` ya modela— y, si
  se mantiene el número, decir bajo qué supuesto de proceso único.

### 16. Numéricos sueltos que no cierran contra las tablas

- **Gravedad**: menor
- **Dónde**: p. 91 `:1769-1770`; p. 90 `:1731-1733`; p. 88 `:1626`
- **Cita 1**: "En utilización deja el dispositivo libre el 44 % del tiempo,
  contra el 25 % de MPS y el 10 % de Ray."
  **Problema**: 44 % y 25 % salen de la Tabla 5.11 (56.1 y 74.8), pero Ray es
  83.6 (→ 16.4 %) con su mejor planificador y 92.5 (→ 7.5 %) con FIFO. El 10 %
  no es ninguno de los dos.
- **Cita 2**: "mientras MPS y Ray se mueven entre 1.2 y 2.5".
  **Problema**: Ray (mejor plan.) llega a 2.83 en la misma tabla.
- **Cita 3**: "la única que produce un cambio de orden de magnitud" (por el
  $2.25\times$ de E15).
  **Problema**: $2.25\times$ es un factor de dos, no un orden de magnitud.
- **Qué haría falta**: corregir el 10 % por el valor de la fila que se esté
  citando y decir cuál es; ajustar el rango a 2.83; y reemplazar "orden de
  magnitud" por "más del doble", que es lo que la tabla dice.

### 17. La Tabla 5.10 y la Fig. 5.26 no se leen solas

- **Gravedad**: menor
- **Dónde**: pp. 86-87, `src/table_ablation.tex` y epígrafes
- **El problema**: ni la tabla ni la figura dicen que la campaña corrió sobre
  **L4** (y no sobre la T4 del resto del capítulo), ni que son **dos**
  repeticiones en lugar de tres, ni que sus números no son comparables con los
  de §5.3–§5.6. Todo eso está solo en la convención de §5.2.1 (`:243-248`),
  cincuenta páginas antes. En una tabla que es el único soporte de las
  atribuciones por componente, el pie debería bastar. Menor pero fácil de
  arreglar. (Adicionalmente, el intervalo de la pérdida fusionada se enuncia
  como "su efecto **sobre el tiempo** queda entre $-1.3$ y $+2.6$ %", `:1535`,
  cuando los números son cocientes de *speedup*: el $+2.6$ corresponde a E16, y
  ahí el tiempo **bajó** 2.5 %. El signo está invertido respecto de la magnitud
  que se nombra.)

### 18. Referente invertido al cerrar la síntesis

- **Gravedad**: menor
- **Dónde**: p. 92, `src/experiments.tex:1820-1821`
- **Cita**: "es un argumento de peso en contra de las dos primeras en entornos
  desatendidos o de larga duración."
- **El problema**: el párrafo enumera Ray (el único que aísla), luego MPS, luego
  el Modelo Unificado. "Las dos primeras" son Ray y MPS, pero el argumento es
  contra MPS y el Modelo Unificado. Bajo cualquier lectura el referente queda
  invertido o ambiguo justo en la oración que fija el orden de la dimensión.
- **Qué haría falta**: "en contra de las otras dos" o nombrarlas.

## Preguntas de defensa

1. ¿Cuánto dura, en segundos, la compilación en cada estrategia? Está en sus
   datos —el secuencial de E07 pasa de 105 s a 210 s— y sin embargo el punto de
   equilibrio se infiere de la ordenada de un ajuste. Si mide $C$ directamente y
   ajusta $T_{on} = C + r\,T_{off}$, ¿le siguen dando 268 s y 1325 s?
2. La caché de grafos de TorchInductor persiste entre corridas por defecto. Sus
   celdas se corren tres veces y se reporta la media. ¿Limpió la caché? Si no,
   ¿por qué el sesgo resultante no es distinto para el Modelo Unificado (un
   grafo fusionado nuevo) que para MPS y Ray ($K$ procesos compilando el mismo
   modelo y compartiendo entrada)?
3. Si el mecanismo es "se paga $K$ veces", el ejecutor secuencial también
   compila $K$ veces. ¿Por qué su punto de equilibrio (1008 s) está un 24 % por
   debajo del de MPS (1325 s)? Y si la respuesta es contención de CPU entre los
   procesos de compilación, ¿cuántos vCPU tenía la instancia, y qué pasa con
   estos resultados en una con el doble?
4. En E06 la ablación dice que agregar `torch.compile` sobre `vmap` **cuesta**
   un 11 % (14.3 s contra 12.9 s) y §5.8 lo dice así en la p. 83, pero la p. 88
   dice que "en E06 aporta $1.41\times$". ¿Cuál de las dos lecturas defiende, y
   qué cambia en las conclusiones de la sección si se leen todos los aportes en
   forma marginal contra la configuración padre?
5. El $1.14\times$ / $1.47\times$ / $2.07\times$ / $2.20\times$ de la p. 91 no
   está en la Tabla 5.11 ni en la Tabla 5.7, y la Tabla 5.11 dice que el pico
   del Modelo Unificado llega a $1.82\times$. ¿Cuáles son "los once experimentos
   del banco", y por qué no figuran entre los tres apartamientos que §5.2.1
   declara como los únicos no tácitos?
6. La ventaja de memoria la atribuye a tres recursos compartidos —contexto CUDA,
   *loader* y grafo compilado— pero la ablación solo varía el tercero. ¿Qué
   fracción del $1.06\times$ corresponde a cada uno, y con qué medición lo
   sostiene?
7. En §5.11 un ensamble de MobileNetV3-S con $K=9$ y búsqueda de
   hiperparámetros cae en dos regímenes que recomiendan estrategias distintas.
   ¿Cuál gana, y con qué umbral de $K$ y de duración se decide sin correr el
   experimento primero?

---

# J09 — informe completo

# Capítulo 6 — Conclusiones y Trabajo Futuro (pp. 95–100) — revisión

## Veredicto

El capítulo está bien escrito y, en su mayor parte, bien anclado: las tres
observaciones transversales (energía, utilización, compilación) tienen número y
sección detrás, y la sección de limitaciones reconoce cosas que muchos autores
callarían —el tope de SMs de MPS, las tres repeticiones, las dos de la
ablación—. Lo que lo frena son cuatro cosas: (a) el mensaje de cierre enuncia
un criterio de selección por tamaño de modelo que el propio §5.11 declara
equivocado, y lo respalda con dos máximos que salen de una única celda del
banco; (b) varias afirmaciones fuertes valen sólo en el bloque sin compilar de
la Tabla 5.9 y se enuncian sin esa condición; (c) la línea de trabajo futuro
más desarrollada —poda dentro del Modelo Unificado— se apoya en un mecanismo
que, según §5.9, no ahorra trabajo; y (d) la contribución 3 anuncia una
evaluación sobre las cargas de referencia de UnifiedNN que el Capítulo 5 no
hace. Ninguna es irreparable: casi todas se arreglan trasladando al capítulo
condiciones que el Capítulo 5 ya escribió.

## Fortalezas

- **La sección de limitaciones no es de trámite.** El tope
  `⌊100/k*⌋` de MPS con su lectura correcta ("cota inferior en los experimentos
  de mayor concurrencia", p. 97, `conclusions.tex:106-114`) es una salvedad que
  juega en contra de la propia contribución y está escrita sin adorno. Lo mismo
  con las dos corridas de la ablación y con el reconocimiento explícito de que
  tres repeticiones caracterizan mal la variabilidad.
- **Las tres observaciones de "Lo que no se ve mirando solo el tiempo"** (p. 95,
  `:36-50`) están todas verificadas: el 26/30 sale de `experiments.tex:712`; la
  inversión utilización/tiempo en la carga más pesada sale de E11 (Ray 99.1 % y
  1.45× contra 1.79× de MPS, `experiments.tex:958-963`); el signo asimétrico de
  la compilación sale de las medianas de §5.8 (+24.9 / +21.6 / +7.7 / −2.1 %).
  Y el argumento de que la energía es potencia por tiempo está sostenido por la
  medición y no sólo por la identidad: potencia relativa mediana de 1.00–1.03×
  y `r = 0.89` entre log-energía y log-tiempo (`experiments.tex:729-737`).
- **El trabajo futuro no es una lista de deseos.** Casi todos los puntos son
  continuaciones concretas con la condición de aplicabilidad dicha: el umbral de
  `K` por debajo del cual caer a *eager* es gratis, el contraste de techo
  analítico contra techo empírico, la tensión del *batch* estocástico al
  compartir *pipeline* entre pliegues. El párrafo introductorio que exige medir
  y no sólo implementar (p. 97, `:147-155`) es exactamente el reparo correcto.
- **La contrapartida del *loader* compartido** (p. 99, `:222-234`) es un caso
  raro y valioso: el autor identifica un efecto que perjudica su propia
  contribución, lo acota con el resultado del apéndice, y dice qué medición
  faltaría (la calidad del comité agregado, que el banco no calcula).

## Objeciones

---

### 1. El mensaje central enuncia el criterio de selección que §5.11 declara equivocado, y lo respalda con dos máximos de una única celda

- **Gravedad**: bloqueante
- **Dónde**: p. 97, `src/conclusions.tex:136-140`
- **Cita**: «con las estrategias adecuadas ---en particular CUDA MPS para
  modelos medianos y grandes, y el Modelo Unificado para cargas homogéneas de
  modelos pequeños--- es posible obtener reducciones de tiempo de hasta $5.8\times$
  y de energía de hasta $6\times$»
- **El problema**: tres fallas superpuestas en la oración que el lector se
  lleva.
  1. **El criterio.** §5.11 cierra el análisis diciendo lo contrario:
     «el criterio de elección no es el tamaño del modelo sino el producto entre
     tamaño y $K$» (`experiments.tex:1859-1860`), y en E11 —cinco pliegues de
     ResNet-50, la carga más grande del banco— el Modelo Unificado supera a MPS.
     §5.10 agrega la otra condición: «la elección de estrategia no es separable
     de la decisión de compilar: sin compilación la síntesis recomienda MPS, y
     con compilación recomienda el Modelo Unificado por las cuatro dimensiones
     juntas» (`experiments.tex:1718-1721`). El cierre del capítulo 6 borra las
     dos condiciones y deja en su lugar la única variable que el capítulo 5
     descartó.
  2. **La procedencia de los números.** $5.8\times$ es el 5.78 de E06 y $6\times$
     es el $1/0.16$ de E06 (`tab:integral`, rangos del Modelo Unificado sin
     compilar: Spd [0.70, 5.78], energía [0.16, 1.41]). Son la **misma celda**:
     un ensamble de quince MLP sobre California Housing, sin compilar, con el
     *baseline* ocupando la GPU un 9 % del tiempo (`experiments.tex:924`). La
     mediana de esa misma columna es 1.23×.
  3. **La atribución.** La oración nombra a MPS primero y luego da máximos que
     MPS no alcanza en ningún experimento: su mejor *speedup* es 2.48× y su
     mejor energía 0.56 (`tab:integral`). Un lector razonable leerá que MPS
     puede dar 5.8×.
- **Qué haría falta**: reescribir el cierre con el criterio de §5.11 y con un
  estadístico central además del extremo. Por ejemplo: «con las estrategias
  adecuadas —MPS cuando el trabajo no se comparte, el Modelo Unificado cuando
  el producto entre tamaño de modelo y $K$ deja algo que repartir y la corrida
  es lo bastante larga para compilar— se obtienen medianas de 1.4–1.6× en
  tiempo y 0.64–0.71 en energía sobre quince experimentos, con picos de 5.8× y
  6× en el caso más favorable (E06)».

---

### 2. La poda propuesta para el Modelo Unificado no ahorra trabajo con el mecanismo que el capítulo invoca

- **Gravedad**: mayor
- **Dónde**: p. 98, `src/conclusions.tex:165-171`
- **Cita**: «el enmascarado por época que ya congela sub-modelos terminados
  sirve, sin modificaciones, para dar de baja una configuración en el paso que
  decida el planificador, y el \emph{bucket} continúa vectorizado con las que
  siguen vivas. La ganancia esperable es multiplicativa antes que aditiva»
- **El problema**: §5.9 describe el mecanismo y dice justamente lo contrario:
  «Los $K$ sub-modelos de un grupo iteran **siempre**, incluso los que ya
  agotaron su presupuesto de épocas, y la máscara anula su contribución a la
  pérdida y congela su tasa de aprendizaje en cero. Gracias a eso la forma de
  los tensores despachados no cambia en ninguna iteración […] si el grupo se
  encogiera al terminar cada sub-modelo, el grafo se invalidaría y habría que
  recapturarlo» (`experiments.tex:1552-1560`). Es decir: un sub-modelo
  enmascarado **sigue ejecutando su forward y su backward** dentro del lote
  vectorizado. Enmascarar una configuración podada no ahorra un solo *kernel*,
  y todo el valor de la poda es no computar —§5.3.2 lo mide así: el
  *throughput* no se mueve entre FIFO y ASHA (1.7k contra 1.7k en E13) mientras
  el tiempo cae 20–30 % (`experiments.tex:551-554`). La única forma de
  materializar el ahorro es encoger el *bucket*, que es exactamente lo que la
  máscara existe para evitar, y encogerlo obliga a recapturar el grafo — la
  compilación es lo que hace ganar al Modelo Unificado (mediana de 1.23 a 1.44,
  `tab:integral`). La oración es además internamente contradictoria:
  «enmascarado […] sin modificaciones» conserva la forma del tensor, y «el
  *bucket* continúa vectorizado con las que siguen vivas» la cambia.
  Dos problemas menores en la misma frase: (a) «multiplicativa» no se sigue —la
  poda reduce $K$ a lo largo de la corrida y el *speedup* del Modelo Unificado
  escala como $K^{0.54}$ (§5.10), de modo que los dos mecanismos se restan en
  parte; (b) «el enmascarado por época que ya congela» contradice la
  Proposición A.4, que demuestra que la máscara sola **no** congela con momento,
  Adam ni AdamW, y que hace falta anular $\eta$ (`appendix.tex:242-258`).
- **Qué haría falta**: reformular la línea como el problema abierto que es. La
  pregunta correcta no es «incorporar la poda», sino «cómo dar de baja
  configuraciones sin invalidar el grafo capturado»: recompactar el *bucket*
  sólo en los *rungs* de ASHA y pagar una recaptura por *rung* (contable: el
  banco ya mide el *warm-up* como desplazamiento vertical de la recta de §5.8),
  o mantener la máscara y aceptar que la ganancia sea sólo de calidad de
  búsqueda y no de tiempo. Y sustituir «multiplicativa» por el balance real
  entre el trabajo que la poda ahorra y el exponente $K^{0.54}$ que destruye.

---

### 3. La contribución 3 anuncia una evaluación sobre las cargas de referencia de UnifiedNN que el Capítulo 5 no realiza

- **Gravedad**: mayor
- **Dónde**: p. 96, `src/conclusions.tex:86-91`
- **Cita**: «se lo evaluó sobre sus propias cargas de referencia (grupos A y B,
  aquí E16 y E17) en hardware equivalente»
- **El problema**: dos cosas.
  1. **La evaluación.** §5.2 dice que E16 y E17 «no participan de la comparación
     entre estrategias ---no hay un \emph{baseline} secuencial equivalente para
     ellos--- sino únicamente del estudio de ablación»
     (`experiments.tex:189-193`). En la ablación, «Baseline» es el Modelo
     Unificado sin extensiones, no la ejecución independiente
     (`tab:ablation`). Resultado: nada en el documento contrasta la afirmación
     central del trabajo reimplementado —«hasta un 81 % de reducción en tiempo
     de entrenamiento y un 53 % de reducción en consumo de memoria respecto de
     PyTorch vanilla» (`related.tex:194-197`)— contra lo que esta
     reimplementación obtiene sobre las mismas cargas. Una implementación
     independiente de un sistema cuyo código no se publicó vale sobre todo por
     eso, y es lo único que la tesina no reporta.
  2. **«Hardware equivalente».** La L4 comparte arquitectura Ada y 24 GB con la
     RTX 4090 del trabajo original, pero tiene ≈30 TFLOPS FP32 y 300 GB/s de
     ancho de banda contra ≈83 TFLOPS y ≈1008 GB/s: un factor de ~3 en las dos
     magnitudes que deciden cuánto margen de concurrencia queda libre en el
     dispositivo, que es la variable de la que trata toda la tesina. §5.1 lo
     dice con honestidad —«el hardware de nube más próximo disponible para su
     reproducción» (`experiments.tex:19-20`)—; la conclusión lo asciende a
     «equivalente».
- **Qué haría falta**: o bien correr E16/E17 con un *baseline* secuencial y
  reportar la comparación contra el 81 %/53 % del original (es una corrida por
  grupo, barata frente a las trece horas de la ablación), o bien reescribir la
  contribución diciendo qué se hizo realmente: «se lo reimplementó y se midió
  el aporte de cada uno de sus componentes sobre sus dos cargas de referencia,
  sin contrastar sus cifras absolutas contra las publicadas por falta de un
  *baseline* comparable». Y cambiar «hardware equivalente» por «hardware de la
  misma arquitectura y capacidad de VRAM, con aproximadamente un tercio de su
  cómputo y de su ancho de banda».

---

### 4. Toda la comparación entre estrategias corre sobre una sola GPU, y la contribución 1 sugiere lo contrario

- **Gravedad**: mayor
- **Dónde**: p. 96, `src/conclusions.tex:73-74`; p. 97, `:129-131`
- **Cita**: «se ejecutaron 17 experimentos (E01--E17) que cubren ensambles,
  validación cruzada, HPO y cargas multi-modelo heterogéneas […] sobre hardware
  T4 y L4»; y, en limitaciones: «las conclusiones son directamente aplicables a
  GPUs NVIDIA con soporte CUDA MPS […]; la transferibilidad a otras
  arquitecturas o a GPUs de otros fabricantes requiere validación adicional»
- **El problema**: según §5.1, E01–E15 corren en T4 y E16–E17 más la ablación en
  L4 (`experiments.tex:11-20`). E16/E17 no participan de la comparación entre
  estrategias, y la ablación sólo repite E01, E06, E12 y E15 comparando
  variantes del Modelo Unificado entre sí. Es decir: **ninguna comparación
  entre estrategias se repitió en una segunda GPU**. Las cuatro leyes de escala
  ($K^{0.54}$, $K^{0.12}$, $K^{0.70}$…), la Tabla 5.9 completa y los puntos de
  equilibrio de compilación (268 s contra ~1300 s) provienen todos de una única
  T4: Turing, 16 GB, 320 GB/s. Esa es exactamente la generalización que un
  jurado marca primero, y el capítulo la deja sin decir mientras la enumeración
  de contribuciones la enturbia con «sobre hardware T4 y L4». La limitación que
  sí se escribe apunta a otra cosa (disponibilidad de MPS por arquitectura), no
  a la validez externa de los exponentes. Es relevante que la T4 tiene 320 GB/s
  y 16 GB: en una GPU con más cómputo por byte de ancho de banda, el punto en
  que la concurrencia deja de rendir se corre, y las tres leyes de escala son
  precisamente las que más deberían moverse.
- **Qué haría falta**: (a) corregir la contribución 1 para que diga que la
  campaña comparativa es de T4 y que L4 sólo se usa en la ablación y en las
  cargas de referencia; (b) agregar a limitaciones un párrafo explícito: los
  exponentes de escala, la tabla integral y los puntos de equilibrio están
  medidos sobre una única GPU, y su transferibilidad a dispositivos con otra
  relación cómputo/ancho de banda o más VRAM no está verificada. Si se quiere
  acotar el riesgo con poco costo, repetir dos o tres experimentos del par
  aislado en $K$ (E05/E06, E03/E04) sobre la L4 ya disponible daría un segundo
  punto para las leyes.

---

### 5. Afirmaciones de robustez de MPS y de huella de memoria del Modelo Unificado que valen sólo en el bloque sin compilar

- **Gravedad**: mayor
- **Dónde**: p. 95, `src/conclusions.tex:24-26`; p. 96, `:53-56`
- **Cita**: «MPS resulta la opción más robusta ---gana la mediana de tiempo y la
  de energía, y es la que menos varía entre experimentos---»; y «Es la única
  estrategia que no multiplica la huella de memoria y la única que acorta el
  tiempo dejando el acelerador libre casi la mitad del intervalo»
- **El problema**: las dos frases mezclan bloques de la Tabla 5.9
  (`tab:integral`, `src/table_integral.tex`).
  - **MPS.** Gana tiempo (1.56) y energía (0.64) **sin compilar**; compilando
    baja a 1.24 y 0.79 y el Modelo Unificado gana las tres columnas (1.44 /
    0.71 / 1.49). §5.10 lo dice: «Compilar da vuelta la tabla»
    (`experiments.tex:1706`). Sobre «la que menos varía»: sin compilar el rango
    de MPS es [1.31, 2.48] y el de Ray FIFO [1.22, 2.31] —empatan—; compilando
    MPS pasa a [0.51, 2.14] contra [1.09, 1.99] de Ray FIFO, de modo que ni
    siquiera es la más estable en ese bloque. Lo que sí es cierto y sí se
    sostiene es que MPS varía mucho menos que el Modelo Unificado ([0.70, 5.78]).
  - **Memoria.** El pico mediano del Modelo Unificado es 1.06 sin compilar pero
    **1.49 compilando**, con máximo de 2.57 (`tab:integral`), y §5.10 lo señala:
    «Al compilar, la memoria del Modelo Unificado pasa de $1.06$ a $1.49$»
    (`experiments.tex:1713-1714`). El capítulo recomienda compilar para esta
    estrategia; en esa configuración la huella mediana es una vez y media la del
    *baseline*. La otra mitad de la oración (44 % de ociosidad) sí vale en las
    dos configuraciones (56.1 % y 52.9 % de utilización), así que sólo la
    memoria necesita la corrección.
- **Qué haría falta**: agregar la condición en las dos frases. «Sin
  compilación MPS es la opción más robusta —gana la mediana de tiempo y la de
  energía y su rango es el más angosto de las cuatro—; compilando, el Modelo
  Unificado gana las tres dimensiones y MPS pasa a poder perder contra el
  secuencial (mínimo de 0.51)». Y: «Es la única cuyo pico de memoria no crece
  con $K$ —mediana de 1.06 sin compilar y 1.49 compilando, contra 1.92–1.96 de
  MPS en las dos—».

---

### 6. La ventaja de Ray en HPO se reporta tres veces sin su costo en calidad, y en la misma página se afirma que ninguna estrategia degrada el entrenamiento

- **Gravedad**: mayor
- **Dónde**: p. 95, `src/conclusions.tex:26-28`; p. 96, `:79-80`; p. 98, `:159-164`
- **Cita**: «Ray gana sin compilación los cuatro experimentos de búsqueda de
  hiperparámetros por una razón ajena a la concurrencia, que es podar
  configuraciones que no prometen»; «verificando además que ninguna estrategia
  degrade la calidad del entrenamiento»; «la poda aporta más que toda la
  diferencia entre estrategias de concurrencia»
- **El problema**: la Tabla 5.7 (`tab:pruning-cost`) da $-4.0$ y $-4.5$ pp en
  E12 y $-3.1$ y $-6.9$ pp en E13 para ASHA e HyperBand, y `tab:integral`
  registra para «Ray (mejor plan.)» un $\Delta$acc mediano de $-0.9$ pp con
  $-7.1$ en el peor caso. §5.7 concluye que «su ventaja en tiempo se compra con
  calidad cuando el espacio de búsqueda es chico»
  (`experiments.tex:1247-1249`) y §5.11 la convierte en la única de sus cuatro
  recomendaciones que es condicional. El capítulo 6 menciona la poda tres veces
  y el costo ninguna. La yuxtaposición es lo que la vuelve grave: la frase
  «ninguna estrategia degrade la calidad» es correcta en su alcance (las tres
  estrategias de concurrencia, a igual trabajo, con Ray restringido a FIFO) pero
  está a dos páginas de la afirmación de que Ray gana HPO por podar, y nada
  advierte al lector de que esas dos oraciones hablan de configuraciones
  distintas de Ray.
  Aparte, la aritmética de «la poda aporta más que toda la diferencia entre
  estrategias de concurrencia» no cierra con los números que la propia frase
  cita: en E12, la poda ahorra $190-134 = 56$ s, mientras la diferencia entre
  la estrategia de concurrencia más rápida y la más lenta es $233-165 = 68$ s
  (`table_hpo.tex`); en E15 la brecha es todavía mayor (MPS 745 s contra 1482 s
  del Modelo Unificado, contra 146 s de ahorro por poda). La afirmación sólo se
  sostiene si «entre estrategias de concurrencia» significa «entre MPS y Ray»,
  cosa que no se dice.
- **Qué haría falta**: (a) en la p. 95, añadir la mitad que falta —«…que es
  podar configuraciones que no prometen, con un costo de entre 3 y 7 puntos de
  *accuracy* cuando el espacio de búsqueda tiene seis configuraciones
  (Tabla 5.7)»—; (b) en la contribución 2, acotar el alcance: «verificando que
  ninguna estrategia **de concurrencia** degrade la calidad del entrenamiento a
  igual trabajo, y midiendo aparte lo que cuesta la poda»; (c) en el trabajo
  futuro, incorporar el reparo que §5.7 ya escribió: el umbral de $K$ a partir
  del cual la poda deja de ser gratuita es un parámetro que la extensión debería
  exponer; (d) precisar contra qué se compara la poda o sustituir la
  afirmación por el «entre un 20 y un 30 %» que da §5.3.2.

---

### 7. La salvedad del tope de SMs de MPS se declara pero no se propaga a la comparación que la necesita

- **Gravedad**: mayor
- **Dónde**: p. 97, `src/conclusions.tex:106-114`
- **Cita**: «Como la configuración sin tope no se midió, los resultados de MPS
  deben interpretarse como una cota inferior en los experimentos de mayor
  concurrencia»
- **El problema**: la salvedad está bien vista y bien escrita, pero queda
  aislada en la sección de limitaciones y no toca la afirmación que decide. El
  vuelco de la Tabla 5.9 al compilar —Modelo Unificado 1.44 contra MPS 1.24,
  veinte puntos de mediana— es precisamente una comparación en la que MPS corre
  estrangulado: con $k^*=15$ en E06 el tope es del 6 % de los SMs por cliente,
  con $k^*=9$ en E15 del 11 %. Si parte de esos veinte puntos son el tope y no
  la estrategia, la contribución propia queda sobrevalorada exactamente donde
  el capítulo la defiende. El propio texto califica el contraste como «una
  verificación de bajo costo que queda pendiente», lo que hace más difícil
  justificar que no se haya hecho antes de escribir la conclusión.
- **Qué haría falta**: correr las celdas de mayor $k^*$ (E06, E15, E02) con MPS
  sin tope —son seis u ocho corridas— y reportar la diferencia; o, si no se
  corren, trasladar la salvedad a la p. 96 junto al vuelco de la tabla, en vez
  de dejarla sólo en la p. 97.

---

### 8. El mecanismo de la fusión se enuncia de dos formas distintas y la de apertura omite la condición que lo hace o lo deshace

- **Gravedad**: menor
- **Dónde**: p. 95, `src/conclusions.tex:31-34`; p. 99, `:215-219`
- **Cita**: «la fusión reparte un costo fijo por paso entre los sub-modelos del
  grupo, de modo que rinde en proporción a cuántos haya y a lo liviano que sea
  cada uno»; y, cuatro páginas después, «un único DataLoader alimenta a los $K$
  sub-modelos, que es una de las razones por las que el Modelo Unificado gana en
  las cargas limitadas por el \emph{pipeline} de datos»
- **El problema**: son dos mecanismos distintos y el Capítulo 5 muestra que el
  segundo es el que decide. §5.3.1 atribuye el extremo de E06 a que «unificar 15
  \emph{jobs} en un único contexto CUDA elimina el \emph{overhead} de
  \emph{scheduling} entre procesos y, en un ensamble, permite alimentar a los
  quince sub-modelos con un solo DataLoader» y, al pasar a validación cruzada,
  concluye: «Acá el ahorro del \emph{loader} no está disponible […] y con él se
  va la ventaja del Modelo Unificado: sin compilar, MPS lidera los cinco
  experimentos» (`experiments.tex:435-478`). El párrafo de apertura del capítulo
  6 —el que un lector se lleva— nombra sólo el costo fijo por paso, que depende
  de $K$ y del tamaño, y omite la condición de partición compartida. Con esa
  omisión, el cierre («el Modelo Unificado para cargas homogéneas de modelos
  pequeños») no distingue un ensamble de una validación cruzada, que es
  justamente donde el resultado se da vuelta. El documento tampoco separa
  cuantitativamente los dos efectos —cuánto del 5.78× es fusión de *kernels* y
  cuánto es un *loader* contra quince procesos de carga compitiendo por los
  núcleos que el estimador reparte—, y el contraste ensamble/CV lo separa por
  signo pero no por magnitud.
- **Qué haría falta**: añadir la condición a la oración de apertura («…y a que
  los sub-modelos consuman la misma partición, sin lo cual el *loader* se
  replica y la ventaja se pierde: en validación cruzada sin compilación MPS
  lidera los cinco experimentos») y, en el cierre, decir «cargas homogéneas de
  modelos pequeños con partición compartida». Para separar magnitudes bastaría
  una celda de ablación más: E06 con un *loader* por sub-modelo.

---

### 9. El «hallazgo» sobre la tasa de amortización es un no-rechazo, y el capítulo tira el número que sí está establecido

- **Gravedad**: menor
- **Dónde**: p. 96, `src/conclusions.tex:80-84`
- **Cita**: «el hallazgo de que la compilación estática se amortiza con la
  duración del entrenamiento sin que el banco detecte que esa tasa dependa de la
  estrategia: lo que la estrategia fija no es cuánto rinde compilar, sino
  cuánto tiene que durar la corrida para que empiece a rendir»
- **El problema**: la formulación es mucho mejor de lo que sería «la compilación
  amortiza con la duración» a secas —la segunda mitad de la oración dice el
  mecanismo correcto, que es el punto de equilibrio por estrategia—, así que la
  objeción es de dosificación y no de fondo. Tres cosas:
  1. La independencia respecto de la estrategia es un **no-rechazo**, no un
     hallazgo: $F(3,52)=1.60$, $p=0.20$, quince celdas por recta, pendientes
     individuales de $-0.14$ a $-0.26$ con intervalos solapados. §5.8 lo aclara
     («lo que el banco descarta es una diferencia de tasa mayor que ese ancho, y
     no toda diferencia», `experiments.tex:1298-1300`); la conclusión conserva
     la forma prudente pero la etiqueta «hallazgo», que es lo que un lector
     apurado convierte en «se demostró que no depende».
  2. Lo que sí está establecido —«se separa con holgura», dice §5.8— es el
     desplazamiento vertical, y el capítulo no da el número: 268 s en el Modelo
     Unificado contra 1008 s en el secuencial, 1322 en Ray y 1325 en MPS. La
     introducción sí lo dice («ese punto separa al Modelo Unificado del resto por
     un factor de cinco», `introduction.tex:94-95`); la conclusión, no. Es un
     caso en que el capítulo es **más débil** que su evidencia.
  3. No se traslada la confusión que §5.8 declara: en las corridas de T4, la
     columna del Modelo Unificado mezcla $+$compilación y $-$*streams*, y «no
     hay ninguna celda con \emph{streams} apagados y compilación apagada que
     permita separarlos» (`experiments.tex:1338-1342`). La ablación sobre L4 la
     acota para E01, E06, E12 y E15, no para el resto.
- **Qué haría falta**: sustituir «el hallazgo de que» por «la constatación de
  que», dar los cuatro puntos de equilibrio (268 s contra ~1000–1325 s) que son
  el resultado que sí se sostiene, y agregar media línea sobre la confusión
  compilación/*streams* en T4 y su acotación parcial en L4.

---

### 10. La afirmación técnica sobre la que descansa el trabajo futuro del techo de aprovechamiento es incorrecta

- **Gravedad**: menor
- **Dónde**: p. 99, `src/conclusions.tex:209-213`
- **Cita**: «medir la ocupación de SMs de forma directa exigiría contadores de
  nivel \emph{profiler} (\texttt{ncu}, CUPTI) que serializan los lanzamientos y
  por lo tanto impiden medir el tiempo \emph{wall-clock}»
- **El problema**: es cierto para `ncu` —serializa *kernels* por defecto para
  hacer *replay*— pero no para «contadores de nivel *profiler*» en general.
  DCGM expone `DCGM_FI_PROF_SM_ACTIVE` y `DCGM_FI_PROF_SM_OCCUPANCY` por
  muestreo continuo con multiplexado de contadores, sin serializar los
  lanzamientos; NVIDIA los documenta explícitamente para monitoreo en
  producción y con soporte de MPS, que es exactamente el escenario del barrido
  propuesto. Dentro de CUPTI, lo que serializa es el *replay* de rangos de la
  Profiling API, no la Activity API de trazado. El error importa doble porque la
  misma afirmación aparece en §5.1 (`experiments.tex:65-68`) sosteniendo el
  argumento de que la utilización temporal de NVML es lo único disponible —y el
  trabajo ya instrumenta NVML vía `pynvml` para la energía, de modo que la
  medición que se declara imposible está a una biblioteca de distancia.
- **Qué haría falta**: corregir la frase a «`ncu` serializa los lanzamientos y
  no sirve para medir *wall-clock*; DCGM expone SM active y SM occupancy por
  muestreo sin serializar, a costa de una resolución temporal más gruesa, y es
  la vía que este barrido debería usar». Y, ya que el trabajo futuro es medir
  el techo, convertir eso en parte del plan en vez de en un impedimento.

---

### 11. El 80 % de solapamiento entre pliegues es el número equivocado para lo que la oración enuncia

- **Gravedad**: menor
- **Dónde**: p. 99, `src/conclusions.tex:237-240`
- **Cita**: «Con cinco pliegues los conjuntos de entrenamiento se solapan en un
  $80$\,\%, de manera que cada muestra atraviesa el \emph{pipeline} de
  transformación cuatro veces por época»
- **El problema**: con $K=5$, dos conjuntos de entrenamiento comparten $3/5$ del
  *dataset*, que es el $75\,\%$ de cada uno de ellos ($4/5$), no el $80\,\%$. El
  $80\,\%$ es otra cantidad: la fracción de pliegues en cuyo conjunto de
  entrenamiento aparece cada muestra ($4/5$), y es la que efectivamente sostiene
  el «cuatro veces por época» que sigue. La conclusión que se saca es correcta;
  la premisa como está enunciada, no.
- **Qué haría falta**: «con cinco pliegues cada muestra pertenece al conjunto de
  entrenamiento de cuatro de ellos, de manera que atraviesa el *pipeline* de
  transformación cuatro veces por época».

---

### 12. Entrada bibliográfica de Zico incorrecta, y atribución conjunta que no corresponde a los dos sistemas

- **Gravedad**: menor
- **Dónde**: p. 100, `src/conclusions.tex:272-275`; `tesina.bib:112-119`
- **Cita**: «Salus~\cite{salus} y Zico~\cite{zico} muestran que conmutar
  trabajos en el límite de una iteración y compartir la memoria efímera entre
  ellos permite sostener más entrenamientos concurrentes»
- **El problema**: dos cosas.
  1. La entrada del `.bib` está mal en título, congreso y autores: figura como
     «Zico: Toward GPU Utilization Efficiency for DNN Training», NSDI 2021, de
     «Kim, Gangmuk; Jeong, Jeongseob; Kim, Jinkyu; Park, Myeongjae». El trabajo
     es *Zico: Efficient GPU Memory Sharing for Concurrent DNN Training*, de
     Gangmuk Lim, Jeongseob Ahn, Wencong Xiao, Youngjin Kwon y Myeongjae Jeon,
     en **USENIX ATC 2021**. Los apellidos están tomados por nombres de pila,
     falta un autor y el estilo `alpha` imprime en consecuencia una clave
     equivocada ([KJKP21], p. 100). Es la clase de error que un jurado verifica.
  2. La conmutación en el límite de la iteración es el mecanismo de Salus; Zico
     comparte memoria efímera siguiendo el patrón de uso de los *jobs*, no
     conmuta trabajos. La oración se los atribuye a los dos.
- **Qué haría falta**: corregir la entrada del `.bib` y desdoblar la atribución
  («Salus muestra que conmutar trabajos en el límite de una iteración, y Zico
  que compartir la memoria efímera entre ellos, permiten…»).

---

### 13. La ablación cubre menos de lo que la contribución 3 dice, y la «mejora aplicable al diseño original» descansa en un experimento con dos corridas

- **Gravedad**: menor
- **Dónde**: p. 96, `src/conclusions.tex:89-91`
- **Cita**: «se cuantificó por ablación el aporte de cada componente,
  identificando en los \emph{streams} por \emph{bucket} una mejora aplicable al
  diseño original»
- **El problema**: §5.9 acota las dos mitades y la conclusión no traslada
  ninguna.
  - **Cobertura**: «Queda fuera la validación cruzada y quedan fuera los modelos
    grandes, de modo que lo que sigue acota el aporte de cada componente sobre
    estos seis y no sobre el banco entero» (`experiments.tex:1435-1438`). Y para
    la pérdida fusionada el resultado no es una cuantificación sino una no
    detección: «No se detecta ningún aporte atribuible a esta extensión».
  - ***Streams***: rinden en **un solo** experimento, E17, con dos corridas, y
    §5.9 cierra con la reserva de mecanismo: «no hay traza de \emph{kernels} que
    muestre dos \emph{buckets} ejecutándose a la vez […] también lo sería con una
    reducción de las burbujas entre lanzamientos sin superposición efectiva»
    (`experiments.tex:1612-1620`). La sección dice «sugiere»; la conclusión dice
    «identificando». Se suma que §5.8 señala que la compilación —la extensión más
    rentable— obliga a apagar los *streams*, de modo que la mejora sólo existe en
    la rama no compilada.
- **Qué haría falta**: «se midió el aporte de cada componente sobre seis de los
  diecisiete experimentos (quedan fuera la validación cruzada y los modelos
  grandes), con dos corridas por configuración; sobre la carga heterogénea de
  referencia, los *streams* por *bucket* —que el diseño original no contempla—
  rinden 1.47× con un 33 % menos de energía, un resultado compatible con el
  solapamiento aunque el banco no lo separe de una reducción de burbujas entre
  lanzamientos».

---

### 14. `src/publications.tex` no está incluido en el documento, y con él se cae el único puntero al artefacto

- **Gravedad**: menor
- **Dónde**: `src/publications.tex` (archivo completo); `main.tex`
- **Cita**: «El banco de experimentos completo […] junto con los resultados
  crudos de las 504 corridas y el código que genera todas las figuras y tablas
  de este documento están disponibles en
  \url{https://github.com/joaquinarroyo/Tesina}»
- **El problema**: no hay ningún `\input`/`\include` de `publications.tex` en
  `main.tex` ni en ningún otro `.tex`, y el PDF compilado no tiene sección de
  publicaciones (pp. 95–100 pasan de las conclusiones al Apéndice A en la
  p. 101). Consecuencia concreta para la reproducibilidad: esa URL es la
  **única** de todo el árbol de fuentes fuera del `.bib`, de modo que el
  documento tal como está compilado no le dice al lector dónde está el «marco de
  *benchmarking* reutilizable» que la contribución 1 reclama, ni los datos
  crudos de las 504 corridas. También queda fuera la declaración de que no hay
  publicaciones derivadas, que muchos reglamentos de tesina piden explícitamente.
- **Qué haría falta**: incluirlo (por ejemplo como sección 6.2 o como capítulo
  breve tras las conclusiones) o, como mínimo, llevar la URL del repositorio a
  §5.1 y a la contribución 1. Verificar además si el reglamento de la carrera
  exige la declaración de publicaciones derivadas.

---

### 15. Dos afirmaciones sobre las que conviene marcar el estatus epistémico

- **Gravedad**: menor
- **Dónde**: p. 99, `src/conclusions.tex:226-228` y `:242-244`
- **Cita**: «porque la inicialización ---la fuente de diversidad de mayor peso---
  se conserva distinta»; «Compartir el \emph{pipeline} entre pliegues y
  seleccionar por sub-modelo evitaría ese trabajo redundante»
- **El problema**: la primera es una afirmación sobre el peso relativo de las
  fuentes de diversidad en un ensamble, que el documento no mide ni cita —el
  apéndice la enuncia igual de desnuda (`appendix.tex:337-338`)— y de la que
  depende la conclusión de que el efecto del *loader* compartido es «chico». La
  segunda propone eliminar trabajo redundante de CPU, pero el capítulo no
  reporta en ningún lado si el *pipeline* de datos es el cuello de botella en
  los experimentos de validación cruzada: §5.9 lo diagnostica para E16 y §5.3.1
  lo invoca para los ensambles, y de los cinco experimentos de CV no hay una
  medición de saturación de *workers*. Sin ella, «evitaría ese trabajo
  redundante» es cierto y «mejoraría el tiempo» no está establecido.
- **Qué haría falta**: marcar la primera como hipótesis («cabe esperar que el
  efecto sea acotado si la inicialización domina la diversidad, cosa que este
  trabajo no mide») y, en la segunda, decir qué mediría primero: la fracción del
  paso que en E07–E11 se pasa esperando datos, que es lo que decide si el ahorro
  se traduce en tiempo.

---

## Preguntas de defensa

1. **Sobre el cierre del capítulo.** La Tabla 5.9 dice que sin compilar gana MPS
   y compilando gana el Modelo Unificado, y §5.11 cierra con «el criterio de
   elección no es el tamaño del modelo sino el producto entre tamaño y $K$».
   ¿Por qué el mensaje central de la tesina recomienda «MPS para modelos
   medianos y grandes» —el criterio que su propio capítulo de resultados
   descarta— y en qué régimen exacto vale esa recomendación?

2. **Sobre la poda dentro del Modelo Unificado.** §5.9 explica que los
   sub-modelos enmascarados siguen iterando precisamente para que la forma de
   los tensores no cambie y el grafo capturado siga siendo válido. Si una
   configuración podada sigue ejecutando su *forward* y su *backward*, ¿de dónde
   sale el ahorro de tiempo? Y si la respuesta es encoger el *bucket*: ¿cuánto
   cuesta recapturar el grafo por cada *rung* de ASHA, y qué queda de la ganancia
   «multiplicativa» cuando la poda le baja $K$ a una estrategia cuyo *speedup*
   escala como $K^{0.54}$?

3. **Sobre la reproducción de UnifiedNN.** E16 y E17 son los grupos A y B del
   trabajo de referencia, pero no tienen *baseline* secuencial. ¿Con qué número
   de este documento puede un lector decidir si la reimplementación reproduce el
   81 % de reducción de tiempo y el 53 % de memoria que reportan los autores?
   ¿Qué costaba agregar esa corrida?

4. **Sobre el tope de MPS.** En E06, con $k^*=15$, cada cliente MPS corrió con
   el 6 % de los SMs. El resultado que más favorece a la contribución propia —el
   vuelco de la tabla integral al compilar, 1.44 contra 1.24— es una comparación
   de alta concurrencia contra esa MPS estrangulada. El propio capítulo llama al
   contraste sin tope «una verificación de bajo costo que queda pendiente».
   ¿Cuánto de esos veinte puntos sobrevive si se corre?

5. **Sobre los números del cierre.** $5.8\times$ y $6\times$ son la misma celda:
   E06, Modelo Unificado, sin compilar, quince MLP sobre un *dataset* tabular con
   el *baseline* usando la GPU un 9 % del tiempo. Las medianas de esa columna son
   1.23× y 0.83. ¿Cuál de los dos pares de números describe mejor lo que un
   equipo con una T4 puede esperar de su propia carga?

6. **Sobre la generalización.** Las tres leyes de escala, la tabla integral y los
   cuatro puntos de equilibrio de compilación provienen de una única T4. La L4
   estaba disponible y se usó para la ablación. ¿Por qué no se repitió al menos
   uno de los pares que aíslan $K$ (E05/E06, E03/E04) sobre ella, y qué esperaría
   que pasara con el exponente $K^{0.54}$ en una GPU con tres veces más ancho de
   banda?

---

# J10 — informe completo

# Apéndice A (pp. 101-107) y Bibliografía (pp. 108-110) — revisión

## Veredicto

El apéndice está bien concebido: identifica la objeción correcta, la contesta
con resultados enunciados y demostrados, y separa con honestidad tres regímenes
(igualdad exacta / igualdad en distribución / desigualdad acotada). Pero como
justificación formal de la contribución central tiene un hueco estructural: prueba
la separabilidad del **gradiente** y de ahí salta a la igualdad de la **trayectoria
del optimizador**, que es lo que el Capítulo 5 necesita, sin probar nunca que el
paso del optimizador sea separable por bloque — y bajo la configuración real del
banco (precisión mixta activada en 15 de 17 experimentos) esa separabilidad no se
cumple. A eso se suma un error matemático en el punto (3) de la Proposición A.3 y
una §A.7 que se declara exhaustiva ("quedan tres diferencias") omitiendo
precisamente la diferencia que el propio Capítulo 5 mide. La bibliografía está
razonablemente completa pero tiene una entrada que no resiste verificación, dos
mal tipadas y convenciones inconsistentes.

## Fortalezas

- El planteo de A.1 es el correcto para un apéndice de este tipo: la tabla de
  alcance primero, la demostración después, y cada fila remitiendo al resultado
  que la establece (`appendix.tex:19-20`, `:76-77`). Un jurado puede auditar el
  apéndice por la tabla.
- La Proposición A.4 (alineación de índices, p. 104) es exactamente el tipo de
  verificación que casi nadie escribe y que sí hace falta: el error que previene
  ---`repeat_interleave` en lugar de `repeat`--- no cambia ninguna forma de tensor
  y por lo tanto no lanza excepción (Observación A.5, `appendix.tex:225-231`). El
  argumento por división entera es correcto y completo.
- La Proposición A.6 es un buen resultado y bien elegido: "gradiente nulo no
  implica actualización nula" (`appendix.tex:239-240`) es un error real y frecuente,
  y el tratamiento por familia de optimizador con las constantes numéricas
  ($\mu/(1-\mu)=9$, $\beta_1/\sqrt{\beta_2}\approx0{,}9005$) es verificable. Los
  dos números son correctos.
- La Proposición A.9 y su cota son correctas, y el apéndice se hace cargo de una
  diferencia real en trabajo realizado en lugar de esconderla.
- La Observación A.7 sobre la pérdida de diversidad del ensamble, y el
  reconocimiento explícito de que el banco no la mide (`appendix.tex:341-346`), es
  una amenaza a la validez que el trabajo no estaba obligado a declarar y declara.

## Objeciones

---

### O1 — El apéndice nunca prueba que el **paso del optimizador** sea separable, y con AMP no lo es

- **Gravedad**: bloqueante
- **Dónde**: p. 102 (Tabla A.1, fila "Trayectoria del optimizador"),
  `src/appendix.tex:37-38`; p. 103, `src/appendix.tex:137-142`
- **Cita**: *"Trayectoria del optimizador & Proposición~\ref{prop:apx:sumavg},
  para las tres familias utilizadas."* (`appendix.tex:37-38`) y *"Un único
  backward sobre $\mathcal{L}$ equivale a $K$ backwards independientes."*
  (`appendix.tex:140-141`)
- **El problema**: hay dos fallas encadenadas.

  (a) **La fila remite a un resultado que no la establece.** La Proposición A.3
  demuestra qué pasa si se **promedia** (rompe SGD, perturba Adam); no demuestra
  que sumando la trayectoria coincida. Lo único probado en todo el apéndice es la
  igualdad del **gradiente** (Lema A.1). Entre "el gradiente del bloque $i$ es el
  aislado" y "la trayectoria de $\theta_i$ es la aislada" hace falta un paso que no
  está escrito: que la regla de actualización aplicada al bloque $i$ dependa
  únicamente del historial de gradientes de $i$ y de sus propios hiperparámetros.
  Para SGD/Adam/AdamW eso vale por ser reglas elemento a elemento, pero es
  exactamente el supuesto que hay que declarar, porque es falso para cualquier
  optimizador con acoplamiento global (recorte de norma global, LARS/LAMB) y —
  crucialmente — para el escalado de pérdida.

  (b) **Bajo la configuración del banco ese supuesto se viola.** El Capítulo 4
  deja la precisión mixta activada en todos los experimentos salvo los dos MLP de
  regresión (`method.tex:756-760`), lo que implica un `GradScaler` por proceso.
  Con la pérdida fusionada $\mathcal{L}=\sum_i m_i\mathcal{L}_i$ hay **un único
  factor de escala** para los $K$ sub-modelos y **una única decisión de salto de
  paso**: si el gradiente de un solo sub-modelo produce `inf`/`nan`, el paso del
  optimizador se omite para los $K$. En entrenamiento aislado, el sub-modelo sano
  habría dado el paso. Eso es un acoplamiento discreto y real entre sub-modelos,
  no una diferencia numérica de redondeo, y contradice literalmente la fila
  "Exactamente igual / Trayectoria del optimizador". Además el factor de escala
  dinámico lo fija el peor sub-modelo del *bucket*, de modo que el umbral de
  subdesbordamiento de los gradientes de cada sub-modelo depende de los otros
  $K-1$.

  Ninguno de los dos puntos aparece en A.7, que se presenta como la lista completa
  de lo que la fusión no preserva.
- **Qué haría falta**: (i) un corolario explícito, antes de la Tabla A.1, del tipo
  "si la regla de actualización es separable por bloque y cada sub-modelo conserva
  su propio estado e hiperparámetros, la igualdad de gradientes del Lema A.1 se
  propaga a igualdad de trayectorias", con las tres familias verificadas como
  separables; (ii) declarar explícitamente que la equivalencia exige un escalador
  de pérdida **por sub-modelo** (o documentar que se usa uno compartido y agregar
  el salto de paso a A.7 como cuarta diferencia, con el número de saltos
  observados en la campaña); (iii) declarar que no se usa recorte de gradiente
  global — o, si se usa, retirar la fila de igualdad exacta.

---

### O2 — La Proposición A.3(3) es falsa: bajo AdamW el decaimiento desacoplado **no** rompe la invariancia

- **Gravedad**: mayor
- **Dónde**: p. 104, `src/appendix.tex:167-168` (enunciado), `:186-188`
  (demostración), `:191-194` (conclusión)
- **Cita**: *"Bajo AdamW, el decaimiento desacoplado no depende del gradiente, con
  lo que no se reescala y la invariancia se pierde aun con $\varepsilon = 0$."*
- **El problema**: es un non sequitur. La proposición compara entrenar con
  $\bar{\mathcal{L}}$ **a la misma tasa $\eta$** contra el entrenamiento aislado.
  La actualización de AdamW es
  $\theta \leftarrow \theta - \eta\lambda\theta - \eta\,\hat m_t/(\sqrt{\hat v_t}+\varepsilon)$.
  Escalar el gradiente por $c$ deja el segundo término invariante cuando
  $\varepsilon = 0$ (punto (2), correcto) y deja el primero **idénticamente igual**,
  porque no depende del gradiente. Que un término no se reescale no rompe la
  equivalencia: la rompería si se reescalara. Con $\varepsilon = 0$ los dos
  términos coinciden y la trayectoria de AdamW es exactamente la misma. La
  demostración lo dice sin advertirlo: *"ninguna reparametrización de
  $\varepsilon$ lo compensa"* — no hay nada que compensar.

  El decaimiento desacoplado sí rompería la equivalencia si uno **corrigiera** el
  escalado $1/K$ subiendo la tasa a $K\eta$ (el remedio que sugiere el punto (1)
  para SGD), porque entonces el término $\eta\lambda\theta$ quedaría $K$ veces más
  grande. Ese es el enunciado verdadero, y no es el que está escrito.

  La conclusión de diseño (sumar, no promediar) **sigue siendo correcta** — la
  sostiene el punto (1), que es el que aplica al banco, donde el optimizador es
  SGD (`method.tex:562-563`). Lo que falla es uno de los tres puntos de la
  proposición y la frase resumen de `appendix.tex:191-194` (*"la rompe en SGD, la
  perturba en Adam y la rompe en AdamW"*), que en un apéndice cuyo valor es la
  precisión formal no es un detalle.
- **Qué haría falta**: reescribir (3) como *"Bajo AdamW la conclusión de (2) se
  mantiene: el decaimiento desacoplado es invariante al escalado del gradiente, de
  modo que promediar perturba la trayectoria solo por la vía de $\varepsilon$. La
  invariancia sí se pierde si el escalado $1/K$ se compensa elevando la tasa a
  $K\eta$, porque entonces el decaimiento se multiplica por $K$."* Y corregir la
  frase resumen en consecuencia.

---

### O3 — A.7 se declara exhaustiva y omite la única diferencia que el Capítulo 5 efectivamente mide

- **Gravedad**: mayor
- **Dónde**: p. 106, `src/appendix.tex:308-310`; contrastar con
  `src/experiments.tex:1196-1202`
- **Cita**: *"Las secciones anteriores establecen las igualdades exactas. **Quedan
  tres diferencias**, y conviene enunciarlas con la misma precisión, porque de
  otro modo se las confunde con degradación."* (`appendix.tex:308-310`)
- **El problema**: el Capítulo 5 dice lo contrario. En E05/E06 —el único control
  determinista bit a bit del banco— *"El Modelo Unificado se aparta de ese valor
  en $0{,}08$ puntos porcentuales, y el motivo es identificable: la vectorización
  mediante `vmap` agrupa los $K$ sub-modelos en operaciones por lotes y altera el
  orden de las reducciones"* (`experiments.tex:1197-1201`). Es decir: existe una
  cuarta diferencia, es la única que el trabajo consiguió medir, y el apéndice que
  enumera las diferencias no la lista. Peor: la Tabla A.1 rotula el bloque como
  "Exactamente igual" sin ninguna salvedad de aritmética finita, y esa tabla es la
  que un lector va a citar.

  Y no es solo orden de reducciones. Hay al menos tres fuentes estructurales más,
  todas documentadas en el propio Capítulo 4 o 5:
  - **BatchNorm en otra precisión.** La ruta vectorizada llama al *kernel* de
    normalización sin estadísticos acumulados, *"con lo que no hay dtypes que
    reconciliar y la operación corre entera en la precisión de la activación"*
    (`method.tex:824-827`). Bajo AMP la ruta nativa mantiene la normalización en
    fp32; la fusionada la calcula en la precisión de la activación y reconstruye
    la varianza insesgada desde `save_invstd`. Afecta a tres de los cinco modelos
    que alcanzan la ruta vectorizada (`method.tex:845-849`). No es orden de sumas:
    es otro cómputo.
  - **Escalado de pérdida compartido** (ver O1).
  - **`cudnn.benchmark`**, que *"elige el algoritmo de convolución midiendo en
    tiempo de ejecución"* (`experiments.tex:1205-1207`): las formas que ve la ruta
    vectorizada (convolución agrupada de ancho $K$) no son las de la ruta aislada,
    de modo que el algoritmo seleccionado difiere sistemáticamente, no por azar.
- **Qué haría falta**: sustituir "quedan tres diferencias" por una lista con las
  que efectivamente hay, y agregar a la Tabla A.1 un cuarto bloque —"igual en
  aritmética exacta, no bit a bit"— que recoja el orden de reducciones, la ruta de
  normalización bajo AMP y la selección de algoritmo de cuDNN, remitiendo a la
  medición de E05/E06 como su cuantificación. Es una corrección que **fortalece**
  el apéndice: el número existe, es chico y está medido.

---

### O4 — La Observación A.8 afirma independencia de las máscaras de *dropout* sin decir de qué configuración depende

- **Gravedad**: mayor
- **Dónde**: p. 107, `src/appendix.tex:349-356`
- **Cita**: *"Cada máscara sigue siendo Bernoulli($p$) e independiente, por lo que
  tampoco aquí se altera la distribución marginal."*
- **El problema**: bajo `torch.func.vmap` la aleatoriedad no es un efecto
  colateral tolerado sino un parámetro explícito. `vmap` exige declarar
  `randomness` y su valor por defecto es `'error'`; con `randomness='same'` los $K$
  sub-modelos reciben **la misma** máscara de *dropout*, y solo con
  `randomness='different'` reciben máscaras distintas. La afirmación de la
  Observación A.8 es verdadera únicamente bajo el tercer valor, y el documento no
  dice cuál usa — ni en el apéndice, ni en §4.5, donde *dropout* no aparece
  mencionado ni una vez (verificado por grep sobre `method.tex`). El punto no es
  hipotético: MobileNetV3-S participa de E07, E09 y E15 con $K>1$, y su
  clasificador lleva *dropout*, de modo que la ruta se ejercita.

  Si el valor fuera `'same'`, la Observación A.8 sería falsa y —más grave— la
  Observación A.7 estaría incompleta: al *loader* compartido se sumaría una
  segunda fuente de correlación entre miembros del ensamble, y la frase *"la
  diversidad queda librada a la inicialización"* (`appendix.tex:335-336`) seguiría
  valiendo, pero por una razón adicional que no está dicha.
- **Qué haría falta**: una oración en A.8 o en §4.5 que fije el modo de
  aleatoriedad usado bajo `vmap` y, si es `'different'`, que note que ese es
  precisamente el supuesto del que depende la independencia afirmada.

---

### O5 — La Proposición A.4 asume etiqueta compartida, y así no cubre la validación cruzada

- **Gravedad**: mayor
- **Dónde**: p. 102 (Tabla A.1, fila "Emparejamiento predicción--etiqueta"),
  `src/appendix.tex:40-41`; p. 104, `src/appendix.tex:206-213`
- **Cita**: *"Si $y \in \mathbb{R}^{B}$ es **la etiqueta compartida**, el vector
  `y.repeat(K)` tiene en la posición $r = iB+j$ el valor $y_j$"*
  (`appendix.tex:209-211`)
- **El problema**: el supuesto de etiqueta compartida entra a mitad de camino y
  contradice la notación que el propio apéndice fijó dos páginas antes, donde el
  *minibatch* del sub-modelo $i$ es $\{(x_{ij}, y_{ij})\}_{j=1}^{B}$ — con
  subíndice $i$, es decir, distinto por sub-modelo (`appendix.tex:93`). Y no es
  una generalidad ociosa: el Capítulo 4 dice que dentro de un *bucket* los trabajos
  comparten DataLoader *"cuando sus configuraciones de split coinciden"*
  (`method.tex:1055-1056`). En validación cruzada (E07-E11, cinco de diecisiete
  experimentos) los *splits* por definición **no** coinciden, de modo que cada
  sub-modelo ve su propio lote y su propia etiqueta: el tensor de etiquetas es
  $(K,B)$ y el aplanamiento correcto es un `reshape`, no un `repeat`. La
  Proposición A.4 no dice nada sobre ese caso, y la Tabla A.1 lo lista sin
  salvedad como "Exactamente igual".

  El resultado seguramente vale también ahí (el aplanamiento row-major de $(K,B)$
  da la misma correspondencia $r=iB+j$), pero eso hay que escribirlo: la
  proposición tal como está demuestra un caso y la tabla afirma los dos.
- **Qué haría falta**: enunciar A.4 sobre $Y \in \mathbb{R}^{K \times B}$ aplanado
  row-major, y presentar `y.repeat(K)` como el caso particular $Y[i,:]=y$ que
  corresponde al *loader* compartido de ensamble/HPO. Son dos líneas más y cubre
  las tres cargas.

---

### O6 — El mecanismo de congelamiento que A.6 justifica no es el que §4.5 dice implementar, y la "verificación" no tiene referencia

- **Gravedad**: mayor
- **Dónde**: p. 105, `src/appendix.tex:273-276`; p. 102 (Tabla A.1),
  `src/appendix.tex:44-46`; p. 106, `src/appendix.tex:294-302`
- **Cita**: *"el enmascarado debe acompañarse del congelamiento de la tasa de
  aprendizaje [...] y por eso el diseño anula ambas cosas a la vez"*
  (`appendix.tex:273-276`); *"está verificado en los cuatro casos que distingue"*
  (`appendix.tex:46`)
- **El problema**: dos cosas.

  (a) El Capítulo 4 describe un mecanismo distinto: *"Cada sub-modelo mantiene su
  propio optimizador con su tasa de aprendizaje y configuración independiente. Al
  finalizar el paso de backward [...] se llama al paso del optimizador de cada
  sub-modelo **activo**"* (`method.tex:1080-1084`). Si al sub-modelo terminado
  simplemente no se le llama `step()`, la Proposición A.6 describe un fallo que el
  diseño no puede tener, y las dos vías **no son equivalentes en el estado del
  optimizador**: con $\eta_i=0$ los momentos $m_t, v_t$ siguen decayendo y el
  contador de pasos avanza; omitiendo el `step()` quedan congelados. Además,
  `method.tex:605` dice que el optimizador se construye **por bucket**, lo que
  contradice a `method.tex:1080`. El apéndice debería decir cuál de los tres
  mecanismos se implementa, porque su Proposición A.6 solo cubre uno.

  (b) La Tabla A.1 afirma que la propiedad *"está verificado en los cuatro casos
  que distingue"* y §A.6 describe con detalle qué se comprueba
  (`appendix.tex:294-302`), pero no hay ninguna referencia: ni nombre de test, ni
  ruta en `fugue`/`chorus`, ni tabla, ni apéndice de código. Un jurado no tiene
  cómo auditar una verificación de la que solo consta la afirmación de que existe.
- **Qué haría falta**: (i) alinear la descripción del mecanismo entre §4.5 y §A.6,
  o —mejor— probar en A.6 que las dos vías (omitir el paso vs. $\eta_i=0$)
  producen la misma trayectoria de $\theta_i$ aunque difieran en el estado del
  optimizador; (ii) citar el artefacto: nombre del archivo de tests y del
  repositorio, como se hace con cualquier otra evidencia del trabajo.

---

### O7 — "Nueve pasos adicionales con el último gradiente" subestima el efecto en un orden de magnitud

- **Gravedad**: menor
- **Dónde**: p. 105, `src/appendix.tex:247-250`
- **Cita**: *"el desplazamiento acumulado posterior es $-\eta\, b_{t_0}\,\mu/(1-\mu)$,
  que para $\mu = 0{,}9$ equivale a **nueve pasos adicionales con el último
  gradiente**."*
- **El problema**: la fórmula es correcta, la glosa no. $b_{t_0}$ es el *buffer* de
  velocidad, no el último gradiente. En régimen estacionario $b \approx g/(1-\mu) =
  10\,g$, de modo que el desplazamiento posterior es $\approx 90\,\eta\,g$: noventa
  pasos del tamaño de un gradiente, no nueve. La lectura natural del texto hace
  parecer el problema diez veces menor de lo que es, en la proposición cuyo
  propósito es justamente mostrar que enmascarar no alcanza.
- **Qué haría falta**: decir "nueve pasos adicionales del tamaño del último paso"
  (o "con la última velocidad"), y agregar entre paréntesis que en régimen
  estacionario eso equivale a $\approx \mu/(1-\mu)^2 \approx 90$ pasos de gradiente.
  El argumento se refuerza, no se debilita.

---

### O8 — A.3 afirma que el único estado mutable del *forward* son los *buffers* de normalización; A.8 dice lo contrario

- **Gravedad**: menor
- **Dónde**: p. 103, `src/appendix.tex:146-148`; p. 107, `src/appendix.tex:349-352`
- **Cita**: *"El único estado mutable que interviene en el forward son los buffers
  de las capas de normalización"* (`appendix.tex:146-147`) frente a *"El dropout
  consume del generador de números aleatorios del dispositivo, que es único por
  proceso"* (`appendix.tex:350-351`).
- **El problema**: el generador de números aleatorios del dispositivo es estado
  mutable, es único por proceso, y interviene en el *forward*. El párrafo de A.3 es
  el que sostiene la hipótesis del Lema A.1 ("ningún estado se comparta entre
  sub-modelos"), de modo que la contradicción cae justo sobre la pieza que carga el
  peso. No invalida el lema —el consumo del generador no crea dependencia de
  $\mathcal{L}_i$ respecto de $\theta_k$, solo de la realización del azar— pero
  exige la distinción, que el apéndice no hace.
- **Qué haría falta**: reformular como *"el único estado mutable que interviene en
  el forward **y del que depende el valor de $\mathcal{L}_i$ como función de
  $\theta_i$** son los buffers de normalización; el generador del dispositivo es
  estado compartido pero afecta la realización del azar, no la dependencia
  funcional (Observación A.8)."*

---

### O9 — La Proposición A.9 acota donde el valor exacto es trivial, y el "peor caso del banco" se afirma sin números

- **Gravedad**: menor
- **Dónde**: p. 107, `src/appendix.tex:378-384`
- **Cita**: *"la cota vale $0{,}25$\,\%: **a lo sumo $127$** muestras de cada época
  quedan sin consumir"* y *"La configuración más desfavorable del banco es la de
  batches grandes sobre conjuntos chicos, y aun allí el déficit se mantiene por
  debajo del medio punto porcentual de la época."*
- **El problema**: dos cosas.
  (a) Para E01 el valor exacto es inmediato y no es 127: $50{.}000 \bmod 128 = 80$,
  o sea $0{,}16\,\%$. En un apéndice cuyo argumento de venta es la exactitud, usar
  una cota superior donde el resto entero se calcula de memoria llama la atención;
  y el texto mismo señala que el número de muestras descartadas es constante
  (*"siempre las mismas en número"*), luego es un valor, no una cota.
  (b) La afirmación sobre el peor caso del banco no está calculada ni es
  verificable con lo que el documento publica: ni los tamaños de *minibatch*
  barridos en E12-E15 ni los tamaños de partición (California Housing en E05/E06,
  las particiones de entrenamiento de la CV a cinco pliegues, Imagenette en E17)
  aparecen en ningún lado de la tesina. Con $N$ del orden de $10^4$ y $B=256$ la
  cota supera el medio punto, de modo que la afirmación no es obviamente cierta.
- **Qué haría falta**: reemplazar la cota por el valor exacto en E01 (80 muestras,
  $0{,}16\,\%$) y sustituir la frase cualitativa por el máximo real sobre el banco,
  calculado con la tabla de $(N,B)$ de cada experimento — tabla que además hace
  falta publicar por razones de reproducibilidad.

---

### O10 — Notación: colisiones con el Capítulo 4 y dentro del propio apéndice

- **Gravedad**: menor
- **Dónde**: pp. 103-105, `src/appendix.tex:93`, `:102-103`, `:175-176`, `:207`;
  contrastar con `src/method.tex:678` y `:562`
- **Cita**: apéndice: *"$\{(x_{ij}, y_{ij})\}_{j=1}^{B}$ el minibatch"*
  (`appendix.tex:93`); Capítulo 4: *"$\hat{Y} = \operatorname{vmap}(f_\theta)(P,\,
  B,\, X) \in \mathbb{R}^{K \times \mathit{BS} \times \cdots}$"* (`method.tex:678`).
- **El problema**: cuatro colisiones concretas.
  1. **$B$**. En §4.5 $B$ es el argumento de *buffers* de `vmap` y el tamaño de
     lote se escribe $\mathit{BS}$; en A.2 $B$ es el tamaño de *minibatch*. El mismo
     símbolo, dos objetos, en las dos secciones que un lector va a leer juntas.
  2. **$m$**. $m_i$ es la máscara de época (`appendix.tex:102-103`), $m_t$ es el
     primer momento de Adam (`:175`, `:265`) y en §4.5 $m$ es además el momento de
     BatchNorm (`method.tex:829-830`). En la demostración de A.6 conviven $m_i$
     implícito y $m_t$ explícito en el mismo párrafo.
  3. **$C$** aparece en la Proposición A.4 sin definirse (`appendix.tex:207`).
  4. La clave de *bucketing* de A.2 (*"arquitectura, dataset, tamaño de minibatch,
     tarea y familia de optimizador"*, `:83-85`) omite la precisión mixta, que la
     Figura de §4.5 sí incluye (`(CIFAR-10, RN18, BS=64, cls, **amp**, SGD)`,
     `method.tex:562`) y que §4.5 declara parte de la clave
     (`method.tex:763-766`). Además A.2 dice "familia de optimizador" donde §4.5
     dice "configuración del optimizador" (`method.tex:531`), que no es lo mismo si
     la tasa de aprendizaje puede variar dentro del *bucket*.
- **Qué haría falta**: usar $\mathit{BS}$ en el apéndice o $B$ en el capítulo,
  renombrar el primer momento de Adam ($\hat\mu_t$ o $s_t$), definir $C$, y copiar
  literalmente la clave de homogeneidad de §4.5 en A.2 en lugar de reescribirla.

---

### O11 — La descomposición de diversidad se atribuye a una cita que no la contiene, y no aplica a la métrica del banco

- **Gravedad**: menor
- **Dónde**: p. 106, `src/appendix.tex:327-339`
- **Cita**: *"La ganancia de un comité no proviene de que sus miembros sean buenos
  sino de que se equivoquen en muestras distintas~\cite{nnensembles}: promediar $K$
  predicciones descuenta del error medio de los miembros un término de diversidad"*
- **El problema**: la primera mitad es fiel a Hansen & Salamon (1990); la segunda
  no. Lo que se enuncia es la descomposición ambigüedad/error de Krogh & Vedelsby
  (1995), que es un resultado distinto y de otro artículo. Y el matiz importa:
  esa descomposición es una identidad **para el error cuadrático de la salida
  promediada**, mientras que Hansen & Salamon argumentan sobre **voto mayoritario**
  con errores independientes. La métrica de calidad del Capítulo 5 es *accuracy*
  en trece de los quince experimentos comparables, para la cual la descomposición
  no es una identidad. La conclusión (*"menos diversidad [...] no puede mejorar al
  comité"*, `:338-339`) queda entonces apoyada en un resultado que rige para otra
  función de pérdida.

  En el mismo párrafo, *"la inicialización es la fuente de mayor peso"*
  (`:337-338`) se presenta entre guiones como si fuera un hecho establecido, sin
  cita y sin medición. Es defendible en la literatura de *deep ensembles* — el
  trabajo incluso cita `deepensembles` en otros capítulos — pero acá va desnudo.
- **Qué haría falta**: citar Krogh & Vedelsby para la descomposición, decir
  explícitamente que rige para pérdida cuadrática (con lo que se aplica limpio a
  E05/E06 y solo por analogía a los de clasificación), y poner una referencia
  detrás de la afirmación sobre el peso de la inicialización.

---

### O12 — Bibliografía: una entrada que no resiste verificación, dos mal tipadas, una huérfana y convenciones inconsistentes

- **Gravedad**: menor (salvo el primer punto, que es mayor si se confirma)
- **Dónde**: pp. 108-110; `paper/tesina.bib`
- **El problema**, por orden de gravedad:

  1. **`zico` (`tesina.bib:112-119`, [KJKP21] p. 108)** — la entrada no coincide
     con el registro publicado. El trabajo conocido bajo ese nombre es *"Zico:
     Efficient GPU Memory Sharing for Concurrent DNN Training"*, de Gangmuk Lim,
     Jeongseob Ahn, Wencong Xiao, Youngjin Kwon y Myeongjae Jeon, **USENIX ATC
     2021**. La entrada del `.bib` tiene otro título (*"Toward GPU Utilization
     Efficiency for DNN Training"*), otro *venue* (NSDI), y una lista de autores
     donde los nombres de pila y apellidos parecen intercambiados
     (`Kim, Gangmuk` / `Jeong, Jeongseob` / `Park, Myeongjae`). Se cita dos veces
     en el cuerpo. Hay que verificarla contra el original antes de la defensa.

  2. **`nnensembles` (`tesina.bib:143-151`, [HS90] p. 108)** — tipada como
     `@inproceedings` con `booktitle = {IEEE Transactions on Pattern Analysis and
     Machine Intelligence}`. Es un artículo de revista. La salida imprime *"In
     IEEE Transactions on..."*, que es incorrecto, y el estilo descarta el campo
     `number = {10}` que sí está en el `.bib`. Debería ser `@article` con
     `journal`/`volume`/`number`/`pages`. Es, además, la única referencia que el
     apéndice usa.

  3. **`gilman2021concurrency` (`tesina.bib:284-293`, [GW21] p. 108)** — se imprime
     como *"Guin Gilman and Robert J. Walls. Characterizing concurrency mechanisms
     for NVIDIA GPUs under deep learning workloads, 2021."*: sin *venue*, sin
     editorial y sin identificador. El `.bib` sí tiene `eprint`, `archivePrefix`,
     `primaryClass` y `url`, pero el estilo bibliográfico en uso los ignora, de
     modo que el lector no tiene forma de encontrar el trabajo. Es la única
     entrada del documento en esa situación.

  4. **Tres codificaciones distintas para *preprints* de arXiv**, con resultados
     distintos: `journal = {arXiv preprint arXiv:...}` (`chetlur2014cudnn:101`),
     `howpublished = {arXiv preprint arXiv:...}` (`unifiednn:181`,
     `mlperfpower:218`) y `eprint`/`archivePrefix` (`gilman2021concurrency`,
     `dropit`). Las dos primeras se imprimen; la tercera no.

  5. **`wilke2019fundamentals` (`tesina.bib:366-371`)** — está en el `.bib` y no se
     cita en ningún `.tex` (verificado por cotejo exhaustivo de claves `\cite` contra
     claves del `.bib`). No aparece en la bibliografía impresa, así que es solo
     higiene, pero conviene borrarla o citarla donde correspondía.

  6. **Fechas de acceso inconsistentes.** Solo tres entradas web llevan
     `note = {Accedido en agosto de 2026}` (`functorch_ux`, `pytorch_amp_blog`,
     `infer_purity`). Las otras ocho URLs —`nvidia_mps`, `cuda_programming_guide`,
     `cuda_graphs`, `nvidia_cuda_graphs`, `pytorch_compile`, `pytorch_vmap`,
     `nvml_util`, `nsight_compute`— no la llevan. Es material que cambia sin aviso
     de versión: o la lleva toda la documentación web o ninguna.

  7. **El campo `year` de la documentación mezcla dos convenciones**: en unas es el
     año de la versión documentada (`nvml_util`, 2024, R535) y en otras el año de
     consulta (`nsight_compute` 2026, `functorch_ux` 2026), lo que produce
     etiquetas como [NVI26] para un documento sin fecha de publicación propia.

  8. **DOI en 4 de 37 entradas** (`ansel2024pytorch2`, `miger`,
     `robroek2024collocation`, `sencan2025gpuutil`). Varias de las otras lo tienen
     disponible.

- **Qué haría falta**: verificar `zico` contra el original y corregir autores,
  título y *venue*; retipar `nnensembles` como `@article`; agregar a
  `gilman2021concurrency` un `howpublished` o `note` con el identificador de arXiv
  para que se imprima; unificar la codificación de *preprints*; borrar
  `wilke2019fundamentals`; y aplicar fecha de acceso a las once URLs o a ninguna.

---

## Preguntas de defensa

1. **La equivalencia bajo precisión mixta.** La precisión mixta está activada en
   quince de los diecisiete experimentos, y la pérdida que se retropropaga es
   $\sum_i m_i \mathcal{L}_i$. ¿Hay un `GradScaler` por *bucket* o uno por
   sub-modelo? Si es uno por *bucket*: cuando el gradiente de un sub-modelo
   desborda, ¿se saltea el paso de los $K$? ¿Cuántas veces ocurrió en la campaña?
   Y si nunca ocurrió, ¿cómo se sabe?

2. **De gradiente a trayectoria.** El Lema A.1 prueba igualdad de gradientes. La
   Tabla A.1 afirma igualdad de trayectoria del optimizador y remite a la
   Proposición A.3, que trata sobre el promedio. ¿Dónde está la prueba de que el
   paso del optimizador es separable por bloque? ¿Y qué pasaría con esa fila si el
   entrenamiento usara recorte de norma global de gradiente?

3. **AdamW.** ¿Podría rehacer en el pizarrón la actualización de AdamW con la
   pérdida promediada y $\varepsilon = 0$, y mostrar en qué difiere de la
   actualización aislada? Porque el término $-\eta\lambda\theta$ es el mismo en las
   dos y el término adaptativo es invariante al escalado del gradiente.

4. **Aleatoriedad bajo `vmap`.** ¿Con qué valor del argumento `randomness` se
   invoca `vmap`? La Observación A.8 afirma que las máscaras de *dropout* son
   independientes entre sub-modelos, y con `randomness='same'` serían idénticas.
   MobileNetV3-S corre con $K>1$ en E07, E09 y E15.

5. **Validación cruzada.** En E07-E11 los pliegues no comparten partición, luego no
   comparten DataLoader (§4.5). ¿Cómo se apilan las etiquetas en ese caso, y por
   qué la Proposición A.4, que está enunciada para una etiqueta compartida
   $y \in \mathbb{R}^{B}$, cubre esa carga?

6. **`drop_last` en evaluación.** La Proposición A.9 acota el déficit de muestras
   por época de entrenamiento. La misma condición de forma constante, ¿se aplica al
   *loader* de evaluación? Si se aplica, la *accuracy* del Modelo Unificado se
   calcula sobre $\lfloor N_{\text{test}}/B \rfloor B$ muestras y la del *baseline*
   sobre $N_{\text{test}}$, con lo que la comparación de calidad del Capítulo 5 no
   se hace sobre el mismo conjunto.

7. **La verificación de A.6.** La Tabla A.1 dice que el congelamiento *"está
   verificado en los cuatro casos que distingue"*. ¿Dónde está esa verificación —
   archivo, test, repositorio? Y, en el código, ¿el sub-modelo terminado recibe un
   `step()` con $\eta_i = 0$ o directamente no recibe `step()`? Las dos vías dejan
   $\theta_i$ inmóvil pero difieren en el estado del optimizador.

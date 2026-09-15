# Revisión del autor — checklist de trabajo

109 anotaciones sobre `paper/main-anotado.pdf` (copia del build del 2026-09-14):
107 con comentario y 2 resaltados sin texto.

El PDF anotado se preserva en `paper/main-anotado.pdf`. Compilar pisa
`paper/main.pdf` y con él las anotaciones.

## Cómo se trabaja este archivo

1. **Primero las decisiones** (§ Necesitan decisión). Se van resolviendo por
   bloque, uno por vez, y la decisión se escribe en la línea `Cambio:` de cada
   punto.
2. **Después la bajada**: se aplican las decisiones ya escritas más los 23
   triviales.
3. **Después la lectura entera** del documento compilado, para figuras, tablas,
   referencias y espacios en blanco.

### Qué cuenta como trivial

Trivial es que el comentario determine el cambio por completo:

- **Borrar** un pasaje ("quitar", "sacar").
- **Formato**: poner o sacar negrita, mover una tabla.
- **Reemplazar** con las palabras que el comentario dicta explícitamente.

No es trivial nada donde haya que **escribir prosa nueva**: eso pasa por el
autor antes de bajarlo, sin excepción. Un borrado que deje la oración
agramatical y pida una palabra de costura también vuelve acá.

### Estado

- `[ ]` sin decidir · `[x]` **decisión tomada y escrita acá**

La bajada al `.tex` es una pasada aparte, posterior a cerrar todas las
decisiones. Un `[x]` significa que está resuelto *qué* se hace, no que ya esté
hecho.

---

# Triviales — 23

Se aplican sin consultar. La línea `Cambio:` ya está cerrada.

- [ ] **T01** (C01) · p10 · `paper/src/introduction.tex:70` · Cap. 1
      > "Cada estrategia se evalúa con y sin compilación estática
      > **(torch.compile)** y los resultados se analizan en cinco dimensiones"
      · 💬 sacar
      **Cambio: NO se aplica** ---revertido por la decisión de H03---. El
      paréntesis se conserva acá, que pasa a ser la **única** mención de
      `torch.compile` en el Capítulo 1. Sí se aplica H03: "compilación
      estática" → "compilación". Queda: "Cada estrategia se evalúa con y sin
      compilación (\texttt{torch.compile}) y los resultados…"

- [ ] **T02** (C02) · p10 · `paper/src/introduction.tex:93` · Cap. 1, 2ª
      contribución
      > "Se evalúa cada estrategia con y sin compilación estática
      > **(torch.compile)**"
      · 💬 quitar
      **Cambio:** borrar `(\texttt{torch.compile})`, **y** aplicar H03. Queda:
      "Se evalúa cada estrategia con y sin compilación, lo que revela un efecto
      que ningún trabajo previo estudia…"

      *Por qué acá sí y en T01 no:* si se borraba en los dos, el Capítulo 1
      nunca nombraba la herramienta ---`torch.compile` sólo aparece en `:70` y
      `:93`--- y la primera mención caía recién en §3.3. Se conserva en la
      primera aparición.

- [ ] **T03** (C12) · p23
      > "**tamaño de minibatch**"
      · 💬 quitar negrita
      **Cambio:** sacar el `\textbf`.

- [ ] **T04** (C13) · p23
      > "la heterogeneidad impide vectorizar el forward pass de forma conjunta"
      · 💬 no mencionaría esto acá
      **Cambio:** borrar la cláusula. Si la oración queda coja, vuelve a
      decisión.

- [ ] **T05** (C30) · p40
      > "la diferencia es **menor**"
      · 💬 es prácticamente nula
      **Cambio:** "menor" → "prácticamente nula". Verifico el número contra los
      CSV antes de escribirlo.

- [ ] **T06** (C32) · p41
      > "En cargas heterogéneas la ganancia proviene exclusivamente de los
      > streams."
      · 💬 quitar, no presentaría resultados acá
      **Cambio:** borrar la oración.

- [ ] **T07** (C33) · p42
      > "Tabla 4.1: UnifiedNN original [TPM24] frente a esta implementación."
      · 💬 la movería entre texto para evitar espacio en blanco
      **Cambio:** declarar el bloque `table` antes de los párrafos que la
      discuten. Se verifica mirando el PDF, no el `.tex`.

- [ ] **T08** (C37) · p45
      > "el Modelo Unificado descarta el último minibatch incompleto… de modo
      > que es el inverso del tiempo y no agrega nada"
      · 💬 quitar
      **Cambio:** borrar el pasaje.

- [ ] **T09** (C41) · p48
      > "y eso condiciona lo que puede afirmarse: con n = 2 las diferencias de
      > pocos puntos porcentuales no se distinguen de la variabilidad"
      · 💬 quitar esto, que solo quede cuánto y por qué
      **Cambio:** borrar desde "y eso condiciona"; queda el número de
      repeticiones y su motivo. Misma sección que D14.

- [ ] **T10** (C42) · p48
      > "La campaña principal se ejecutó por bloques de estrategia… La
      > conclusión de esas celdas se sostiene entonces a pesar del sesgo, no
      > gracias a él."
      · 💬 quitar esto, suponemos que los resultados son consistentes y
      cualquier modificación de entorno inevitable quedó dentro del ruido
      esperado
      **Cambio:** borrar el pasaje entero (bloques temporales, deriva térmica y
      el sesgo de los 2,20 GHz). Misma sección que D14.

- [ ] **T11** (C43) · p48
      > "La instancia aporta ocho núcleos, y cada estrategia los reparte según
      > su forma…"
      · 💬 quitar, queda en hardware los núcleos y listo
      **Cambio:** borrar. Los núcleos quedan en la tabla de hardware (D14).

- [ ] **T12** (C45) · p49
      > "La clase de tamaño se define por cantidad de parámetros… y los tres se
      > mueven en el mismo sentido."
      · 💬 quitar
      **Cambio:** borrar el pasaje.

- [ ] **T13** (C47) · p51
      > "Cómo se presenta cada dimensión de costo. Las cuatro siguen el mismo
      > formato…"
      · 💬 quitar, para mí es redundante e innecesario
      **Cambio:** borrar el apartado.

- [ ] **T14** (C48) · p52
      > "El factor de compilación va adentro del panel…"
      · 💬 innecesario
      **Cambio:** borrar el apartado.

- [ ] **T15** (C50) · p52
      > "Para el Modelo Unificado las dos columnas no son un flag sino los dos
      > terminales de rama de §4.5…"
      · 💬 innecesario
      **Cambio:** borrar el pasaje.

- [ ] **T16** (C56) · p53
      > "Su figura hermana, la de memoria, está en §5.5, y los dos exponentes
      > se leen juntos en §5.10."
      · 💬 quitar
      **Cambio:** borrar la oración.

- [ ] **T17** (C60) · p62
      > "entrenar los quince MLP a la vez cuesta el 16 % del baseline"
      · 💬 dejar en negrita
      **Cambio:** poner el pasaje en `\textbf`.

- [ ] **T18** (C62) · p67
      > "Entrenar quince modelos pequeños a la vez le cuesta, en memoria,
      > prácticamente lo mismo que entrenar uno"
      · 💬 en negrita
      **Cambio:** poner en `\textbf`.

- [ ] **T19** (C66) · p71 · epígrafe de `fig:scatter_util` (Figura 5.16)
      > "Los marcadores siguen la convención de la Figura 5.9; el baseline
      > aparece como una serie más y queda fuera de la elección de nombres."
      · 💬 quitar esto
      **Cambio:** borrar del epígrafe.

      **H10 · la frase además es inexacta.** Comparadas las leyendas de los dos
      PNG: ■ MPS, ▲ Ray y ◆ Modelo Unificado coinciden, pero el **Baseline no**
      ---★ en la Figura 5.9, ● en la 5.16---. Borrarla se lleva también esa
      inexactitud. Si C68 re-renderiza la 5.16 faceteada, conviene ver si las
      dos quedan con la misma convención de marcador.

- [ ] **T20** (C90) · p89
      > "en uno donde llegan jobs de forma continua, es la diferencia entre
      > admitirlos y rechazarlos"
      · 💬 negrita
      **Cambio:** poner en `\textbf`.

- [ ] **T21** (C102) · p95
      > "**cuatro formas**"
      · 💬 cambiar x el baseline y las tres estrategias
      **Cambio:** "cuatro formas" → "el baseline y las tres estrategias".
      Misma decisión de fondo que D07; acá la redacción ya está dictada.

- [ ] **T22** (C105) · p96
      > "es reconocer, en la carga que se tiene, qué parte del trabajo es la
      > misma para todos"
      · 💬 negrita
      **Cambio:** poner en `\textbf`.

- [ ] **T23** (C108) · p100
      > "Al momento de la presentación de esta tesina no se han derivado de
      > ella publicaciones en congresos ni en revistas con referato."
      · 💬 quitar esto
      **Cambio:** borrar la oración.

---

# Necesitan decisión — 86 en 25 bloques

Los bloques están ordenados por dependencia, no por página: los que arrastran a
otros van primero. Dentro de cada bloque, orden de documento.

## D01 · Ray o Ray Tune — C06, C07, C23

Una sola decisión de nomenclatura, tres apariciones. Arrastra cómo se nombra la
estrategia en todo el documento.

**La convención de hecho ya existe** y el cambio la formaliza: **"Ray" ~200
veces** ---todas las tablas y todo el Capítulo 5--- contra **"Ray Tune" 10
veces**, concentradas donde se presenta la biblioteca. Además `§3.5`
(`prev_concepts.tex:306`) ya establece la relación: *"Sobre esas primitivas Ray
construye Ray Tune, la biblioteca de experimentación que es la que esta tesina
usa"*.

**Y las tablas las genera fugue**, y dicen "Ray": renombrar la estrategia a
"Ray Tune" obligaría a regenerar tablas además de tocar ~200 menciones.

**Decisión: "Ray" es el nombre de la estrategia; "Ray Tune" sólo al hablar de
la biblioteca.**

- [x] **C06** · p15 · > "Ray Tune" · 💬 por qué Ray Tune y no 'Ray y Ray Tune'?

      **Dónde:** `related.tex:73` · Cap. 2. **Es la misma oración que C05**, así
      que se resuelven juntas.

      **Cambio:** `"Ray Tune~\cite{raytune} pertenece también a ella"` →
      `"Ray~\cite{ray, raytune} pertenece también a ella"`.

- [x] **C07** · p16 · > "Ray," · 💬 Como que Ray opera desde afuera, me perdí

      **Dónde:** `related.tex:124-126` · Cap. 2. La oración arranca con "MPS y
      **Ray**… operan desde afuera" y cambia de nombre a mitad de camino: "---la
      granularidad de **Ray Tune** es el *checkpoint* de época---".

      **Cambio:** `"la granularidad de Ray Tune es el \emph{checkpoint} de
      época"` → `"su granularidad es el \emph{checkpoint} de época"`.

- [x] **C23** · p32 · > "La estrategia basada en Ray Tune" · 💬 Esto quedó mal,
      no es Ray y Ray Tune? O siempre usamos como base Ray Tune?

      **Dónde:** `method.tex:245-250` · Cap. 4 · **título de la §4.4** y su
      primera oración, que usa los dos nombres en una línea.

      **Cambio:**

      ```latex
      \section{Ejecución con Ray}

      La estrategia basada en Ray delega la gestión de la
      concurrencia en el \emph{framework}, y usa Ray Tune~\cite{raytune}
      como capa de experimentación (\S\ref{sec:prev:ray}).
      ```

      **Al aplicar:** revisar las otras 4 apariciones de "Ray Tune" en
      `method.tex` y las 2 de `prev_concepts.tex`, para que sólo queden donde
      se habla de la biblioteca.

## D02 · compile + streams: ¿restricción de PyTorch o decisión propia? — C26, C27, C28, C29, C80, C96

C26 dice que el texto afirma algo falso. Si lo es, se reescribe una vez y se
propaga a los otros cinco pasajes, que dicen lo mismo desde otro ángulo.
También decide si "compilación estática" es el nombre correcto (C29), que toca
T01 y T02.

### C26 + C27 — **DECIDIDO**

**Dónde:** `paper/src/method.tex:844-852` · Cap. 4 Método · §4.5 Modelo
Unificado · bloque **"*Compile* (intra-bucket, rama compile)"** (`:820`).
Hermanos: *vmap* (`:557`), *Streams* (`:738`), *Fused loss* (`:860`) ---los
mismos bloques que marcan C24/C25---.

**Qué se verificó, contra `fugue`:**

- `helpers/training.py:290-293`: *"Default `default` preserves seq/MPS/Ray
  behavior; the unified model passes `reduce-overhead` to enable CUDA Graphs"*.
  Sólo el Modelo Unificado captura.
- `executors/unified.py:1214`: *"streams are dropped (**incompatible with
  cudagraphs capture**)"*.
- `executors/unified.py:1149`: *"Disabled when `ref.compile` is on (**CUDA
  Graphs capture conflicts**)"*.
- `executors/unified.py:1029`: `use_streams = features.streams and not
  ref.compile`.

**El párrafo se contradecía solo:** `:840` dice "es **incompatible** con estas
garantías de ordenamiento" y `:844` dice "**no una restricción** que el
framework imponga". La objeción de C26 es correcta.

El único grano de verdad de la frase original es que PyTorch no apaga los
streams por su cuenta ---falla la captura---, y eso se conserva. Lo que no se
sigue es que por eso "no sea una restricción".

**C27 iba en el mismo paquete:** su mecanismo también estaba mal. Los streams
no fuerzan al grafo "a **recapturarse**"; la captura no llega a completarse.

- [x] **C26** · p39 · > "La exclusión es una decisión de esta implementación y
      no una restricción que el framework imponga" · 💬 completamente falso, es
      una restricción activa de PyTorch
- [x] **C27** · p39 · > "Desactivarlos elimina dependencias de stream no
      deterministas que forzarían al grafo a recapturarse" · 💬 no entendí…

      **Cambio (los dos juntos):** reemplazar las dos oraciones de `:844-850`
      por una sola. Net −15 palabras.

      ```latex
      ...con \texttt{compile=True}, la estrategia omite la creación de
      ambient \emph{streams} y opera sobre el \emph{stream} ambiente
      global. La exclusión no es una preferencia sino una restricción
      del \emph{stack}: la captura exige que todo el trabajo del paso
      quede en el grafo de dependencias del \emph{stream} que captura,
      y los \emph{kernels} emitidos en un \emph{stream} por
      \emph{bucket} quedan fuera. PyTorch no los desactiva por su
      cuenta ---la captura simplemente falla---, de modo que omitirlos
      es lo que permite compilar. Su efecto queda registrado en los
      resultados: toda corrida compilada del Modelo Unificado corrió
      sin ellos, lo que es justamente lo que \S\ref{sec:exp:compile}
      no puede separar del efecto de compilar.
      ```

**Dato para C28:** la asimetría que C28 afirma es **cierta** y está verificada
(`training.py:290`): seq/MPS/Ray compilan con `mode="default"`, sin captura; el
Modelo Unificado con `"reduce-overhead"`. C28 es un problema de redacción, no
de hecho.

### Preliminar en §3.3 — **DECIDIDO**

**Dónde:** `paper/src/prev_concepts.tex`, entre el bloque `torch.compile`
(`:104`) y el de CUDA Graphs (`:112`).

**Por qué:** el documento usa dos capas sin distinguirlas. `torch.compile` es
**JIT** en las cuatro estrategias (Dynamo pone guardas; una forma nueva
recompila, como ya dice `:110`). Encima, y **sólo en el Modelo Unificado**,
`mode="reduce-overhead"` hace que Inductor **capture** el paso en un CUDA Graph
y lo **reproduzca**. Las otras tres usan `mode="default"`: JIT sí, captura no.

- [ ] **H04** · bloque nuevo en §3.3
      **Cambio:** insertar antes del bloque de CUDA Graphs:

      ```latex
      \textbf{Modos de compilación.} \texttt{torch.compile} admite
      varios modos que deciden hasta dónde llega la optimización. El
      modo por defecto genera los \emph{kernels} y los sigue
      despachando uno por uno desde la CPU. El modo
      \texttt{reduce-overhead} agrega la captura en un CUDA Graph, de
      modo que el paso entero se reproduce con una sola llamada. En
      los dos casos la compilación es en tiempo de ejecución y las
      guardas siguen vigentes: lo que el modo cambia es qué se hace
      con el grafo una vez trazado, no cuándo se traza.
      ```

### C28 — **DECIDIDO**

**Dónde:** `paper/src/method.tex:854-859` · Cap. 4 · §4.5 · bloque *"Compile
(intra-bucket, rama compile)"*.

**El hecho está verificado** (`training.py:290`): seq/MPS/Ray en
`mode="default"`, el unificado en `"reduce-overhead"`. Lo que fallaba es la
**razón** ---"porque no imponen la forma de lote constante que la captura
exige"---, que presenta una decisión como una necesidad.

**Razones descartadas, y por qué:**

- *Comparabilidad.* No alcanza: prender `drop_last=True` en las **dos** ramas
  de seq/MPS/Ray habría sido igual de justo y habilitaba la captura.
- *Formas dinámicas.* No existen en este banco. Todo tiene forma estática
  (ver H05).
- *Memoria.* El pool del grafo se replicaría por proceso, lo que encaja con
  §5.8, pero **no se midió**. Ponerlo como razón invita a que pidan el número.
- *Lo que dice el código* es más flojo todavía: *"Default preserves
  seq/MPS/Ray byte-identical behavior"* (`training.py:252`) ---no tocar una
  configuración ya medida---.
- *`drop_last` lo exige `vmap`.* Sólo a medias, y por eso no se usa: el
  docstring de `unified.py:670` bundlea dos consumidores ("the vectorised loss
  **and** the CUDA Graph capture"), pero `_vectorized_loss` (`:1658`) acepta
  `Y` como `(K,B)` o `(B,)` y no pide que $B$ sea constante en el tiempo. Lo
  que sí pide es que $B$ **coincida entre los $K$ sub-modelos**: en validación
  cruzada, con $K$ loaders sobre pliegues de largo distinto, los lotes de cola
  tendrían $B$ distinto y no se podrían apilar ---ahí `drop_last` es
  intrínseco---. Con loader compartido (ensamble, HPO de mismo split) $B$
  coincide siempre y `drop_last` queda pedido sólo por la captura. Como no vale
  parejo, no sirve de razón.

**La razón elegida: la naturaleza del despliegue.** Verificada en código:

- Las tres comparten camino genérico ---`seq.py:57` y `mps.py:147` →
  `TrainingManager.train_one`; `ray.py:667` → `_run_training_loop`, y `:769`
  lo dice: *"used by seq, mp and Ray's own"*---.
- Ese camino **no toca el modelo**: `get_model(...).to(device)` y
  `maybe_compile`, y en el loop sólo `model.train()`/`eval()`,
  `model.parameters()` y `autocast`/`GradScaler`. Sin `channels_last`, sin
  `.half()`, sin cirugía de módulos.
- El unificado, en cambio: `MultiModel`, parámetros apilados,
  `functional_call`, `vmap`, pérdida fusionada, máscara de época, ambient
  streams por *bucket*.

**Matiz esquivado:** la precisión mixta *sí* interviene el entrenamiento, en
las cuatro. Por eso la frase habla de **modificar el modelo** y no de
"intervenir el entrenamiento", que invitaría a responder "ya lo intervienen".

- [x] **C28** · p39 · > "Esa captura es además lo que separa a la rama compile
      de lo que compilar significa en las otras tres estrategias" · 💬 no
      entendí

      **Cambio:** reemplazar `:854-859` por:

      ```latex
      Compilar no significa lo mismo en las cuatro estrategias, y la
      diferencia sigue a la del despliegue. El Modelo Unificado
      reescribe el paso de entrenamiento ---parámetros apilados,
      pérdida vectorizada---, de modo que capturarlo en un grafo es
      continuo con lo que ya hace. Las otras tres toman los modelos
      como están: capturar habría exigido modificarlos para habilitar
      una optimización. Al comparar configuraciones compiladas se
      contrastan entonces despliegues completos, y no un mismo
      tratamiento aplicado a cuatro estrategias.
      ```

### H07 · La atribución del punto de equilibrio no se sostiene

**Dónde:** `paper/src/experiments.tex:1481-1484` · Cap. 5 · §5.8, cierre.

**Qué dice:** "compartir el grafo entre $K$ sub-modelos divide el costo fijo
por $K$, y eso es lo que adelanta el punto de equilibrio desde los 1322 y
1325 s de MPS y Ray hasta unos 270."

**El problema.** `reduce-overhead` aporta un ahorro **por paso** (replay en vez
de despacho kernel por kernel) que las otras tres nunca recibieron, y el punto
de equilibrio es *costo fijo / ahorro por paso*: compartir el grafo baja el
numerador, la captura sube el denominador, y **los dos lo adelantan igual**.
§5.8 encontró que lo que se separa entre estrategias es el **desplazamiento
vertical** de las rectas, que es justo donde caen las dos causas. El banco no
las distingue: la ablación varía compile on/off dentro del unificado, nunca el
modo.

**Y los propios números apuntan al modo.** Los cuatro puntos de equilibrio son
268 s (unificado), 1008 s (secuencial), 1322 s (MPS), 1325 s (Ray).

- *Secuencial vs. MPS/Ray* (1008 → 1322): encaja con la historia del texto.
  MPS y Ray lanzan $K$ compilaciones simultáneas que contienden.
- *Secuencial vs. unificado* (1008 → 268): **no encaja.** D03 verificó que el
  secuencial también paga la compilación una sola vez por grupo. Si los dos
  compilan una vez, "dividir el costo fijo por $K$" no explica un factor de
  3,8. Peor: el grafo fusionado es más grande y encima graba un CUDA Graph, así
  que su costo fijo debería ser **mayor**.

Lo que queda para explicar esos 3,8× es el ahorro por paso, y lo único que se
lo da al unificado y no al secuencial es `reduce-overhead`.

**Estado.** La **medición** no está en discusión: compilar le rinde más al
Modelo Unificado. Lo que este banco no sostiene es la **atribución**. Es un
*confound* más serio que el de los streams ---ese está acotado por la ablación
en L4 entre −0,7 % y +1,3 %; éste no está acotado por nada, y `reduce-overhead`
no se nombra en todo el documento---. C28 justifica **por qué el banco es
así**; no habilita la atribución.

- [x] **H07** · `experiments.tex:1481-1484` · cierre de §5.8

      **Corrección sobre el análisis inicial:** el *confound* del modo no
      afecta sólo a la comparación contra el secuencial. MPS y Ray tampoco
      recibieron `reduce-overhead`, así que "ellos pagan $K$ compilaciones" es
      una explicación posible pero **no separada** de la otra, y ninguna está
      medida. Por eso no se atribuye nada, ni siquiera contra MPS y Ray.

      **Cambio:** reemplazar el párrafo por los hechos más la declaración, con
      los dos mecanismos nombrados.

      ```latex
      Los puntos de equilibrio separan al Modelo Unificado de las
      otras tres: unos 270\,s contra 1008 en el secuencial y 1322 y
      1325 en MPS y Ray. Dos mecanismos podrían producir esa
      distancia ---compartir el grafo entre los sub-modelos en lugar
      de compilar uno por proceso, y capturar el paso en un grafo, que
      es lo único que su rama compilada hace y las otras no--- y el
      banco no los separa.
      ```

      Se cae "Las dos condiciones… son en realidad una sola: compartir el grafo
      entre $K$ sub-modelos divide el costo fijo por $K$", que es la atribución
      que no se sostiene.

### C29 — diagnosticado, falta redacción

**Dónde:** `paper/src/method.tex:905` · Cap. 4 · §4.5 · bloque **"Cuáles de
estas extensiones habrían servido al trabajo original"**.

**Qué dice hoy:** "Tres de las cuatro ---vectorización por `vmap`, pérdida
fusionada y compilación estática--- **solo rinden cuando un bucket agrupa
varios sub-modelos de la misma arquitectura**".

**La objeción es de fondo, no de término.** No se discute la palabra
"estática": se discute que la compilación **pertenezca a esa lista**. Mismo
reparo que C86.

**Y lo prueba la propia tesina.** §5.8 (`experiments.tex:1372-1383`): ajustado
contra $K$, $R^2$ entre 0.00 y 0.06 con los cuatro intervalos cruzando el cero;
contra la duración, entre el 56 y el 76 % de la varianza. Y textual: *"Lo que
decide si compilar conviene es cuánto dura la corrida, no cuántos jobs tiene el
grupo"*. **El Capítulo 4 y el Capítulo 5 se contradicen.**

La lista está 2 de 3 bien: `vmap` sobre un solo modelo no vectoriza nada y la
pérdida fusionada sobre una sola pérdida no fusiona nada ---esas dos sí piden
$K>1$---. Compile pide **duración**. Lo que $K$ le mueve es el punto de
equilibrio (268 s contra 1008/1322/1325 s), no el *si*.

**Cautela aplicada:** que la compilación hubiera servido a UnifiedNN se deduce
de la ley de duración de §5.8 ---robusta: pendiente común a las cuatro, $R^2$
entre 0.56 y 0.76---, pero **no está medido sobre su carga**, y la ablación
sobre E16/E17 no lo respalda. Por eso va hedgeado en el texto.

- [x] **C29** · p39 · > "compilación estática—" · 💬 esta no necesariamente en
      mi opinión, que decís?

      **Cambio:** reescribir el bloque `:903-920`. La compilación sale de la
      lista de las que no habrían servido y pasa al lado de los *streams*.
      Arrastra dos frases más: "estas **tres** extensiones" → "estas dos", y se
      cae "es la **única** de las cuatro extensiones que habría beneficiado".

      ```latex
      \textbf{Cuáles de estas extensiones habrían servido al trabajo original.}
      Dos de las cuatro ---vectorización por \texttt{vmap} y pérdida fusionada---
      solo rinden cuando un \emph{bucket} agrupa varios sub-modelos de la misma
      arquitectura, y esa condición es propia del régimen homogéneo que estudia esta
      tesina: en el escenario de nube para el que UnifiedNN fue concebido, las
      solicitudes llegan con arquitecturas distintas, de modo que los \emph{buckets}
      serían chicos y, en el caso frecuente de que ninguna arquitectura se repita
      entre las solicitudes activas, unitarios. Nada lo impone ---si dos usuarios
      piden la misma red, comparten \emph{bucket}---, pero el régimen esperable deja
      a estas dos extensiones sin margen donde rendir en su contexto. No constituyen,
      por lo tanto, una carencia del trabajo original.

      Las otras dos sí. La asignación de un \emph{stream} CUDA propio a cada
      \emph{bucket} ---a cada modelo, en su formulación--- es aplicable tal cual al
      diseño de Taki et al., cuyos sub-modelos son independientes entre sí; el
      trabajo original no la contempla, y la ablación lo confirma sobre E17, la carga
      más parecida al escenario para el que UnifiedNN fue diseñado
      (\S\ref{sec:exp:ablation}). Y la compilación no depende del tamaño del
      \emph{bucket} sino de la duración de la corrida (\S\ref{sec:exp:compile}), de
      modo que habría rendido donde el entrenamiento fuera lo bastante largo,
      \emph{buckets} unitarios incluidos ---extrapolando esa ley, que no se midió
      sobre su carga---.
      ```

      **Se lleva un sitio de H03:** la lista ya no dice "compilación estática"
      sino "la compilación". H03 baja de 8 apariciones a 7.

### H03 · "compilación estática" como término — hallazgo aparte

No es lo que dice C29, pero surgió verificándolo. `prev_concepts.tex:110` dice
que con `torch.compile` "una forma que cambia durante el entrenamiento se paga
en **recompilaciones**". Eso es JIT, no compilación estática. Y `estático` ya
está usado bien dos párrafos más abajo con otro sentido: "Eso exige un **grafo
estático** ---mismas formas, misma secuencia---". El término choca consigo
mismo.

Eran 8 apariciones; **C29 ya se llevó `method.tex:905`**, quedan 7. Ninguna
está suelta: todas caen dentro de algo que ya está en este checklist.

| # | sitio | capítulo / sección | con qué va |
| --- | --- | --- | --- |
| 1 | `introduction.tex:70` | Cap. 1, presentación del banco | **T01**, misma línea |
| 2 | `introduction.tex:93` | Cap. 1, 2ª contribución | **T02**, misma línea, y **C03/D04**: el spoiler está en la línea siguiente |
| 3 | `related.tex:194` | Cap. 2, cierre de trabajos relacionados | **D08** |
| 4 | `related.tex:196` | Cap. 2, ídem | **D08** |
| 5 | `experiments.tex:191` | Cap. 5, §5.2, bloque "Un diseño cruzado, con la compilación como segundo factor" | **C46/D15** ---es exactamente el pasaje que C46 marca--- |
| 6 | `conclusions.tex:13` | Cap. 6, apertura | sin anotación propia |
| 7 | `conclusions.tex:55` | Cap. 6, bloque "Lo que no se ve mirando solo el tiempo", 3ª observación | **H08**, misma oración |

- [x] **H03**
      **Cambio:** "compilación estática" → **"compilación"** a secas, en los 7
      sitios. Saca el adjetivo falso sin meter uno nuevo y libera "estático"
      para el grafo, que es donde `prev_concepts.tex:119` lo usa bien. Net −7
      palabras.

      | # | queda |
      | --- | --- |
      | 1 | `introduction.tex:70` — "con y sin compilación" |
      | 2 | `introduction.tex:93` — "con y sin compilación" |
      | 3 | `related.tex:194` — "la concurrencia y la compilación de modelos" |
      | 4 | `related.tex:196` — "cómo la compilación interactúa con…" |
      | 5 | `experiments.tex:191` — "las dos configuraciones de compilación" |
      | 6 | `conclusions.tex:13` — "con y sin compilación" |
      | 7 | `conclusions.tex:55` — "la compilación no es una mejora uniforme" |

      En 3 y 4 el "de modelos" que ya traía la frase sigue calificando, así que
      no queda desnudo.

      **Enganches, ya resueltos:**
      - *Sitios 1 y 2.* Con T01+T02+H03 el Capítulo 1 se quedaba sin nombrar
        `torch.compile`, que sólo aparece en esas dos líneas. **Decidido: T01
        no se aplica**; el paréntesis se conserva en `:70`, la primera
        mención. T02 sí se aplica. Ver T01/T02 arriba.
      - *Sitio 7.* Está en la misma oración que **H08**. Se tocan juntos.

### H05 · XLM-RoBERTa: la afirmación es falsa

**Dónde:** `paper/src/experiments.tex:1452-1455` · Cap. 5 · §5.8. Única
aparición.

**Qué dice:** "En E17, además, la presencia de XLM-RoBERTa ---con atención
dinámica sobre **secuencias de longitud variable**--- provoca recompilaciones
durante el *warm-up*."

**Verificado en `fugue`:** en E17 (`helpers/experiments.py:273`) XLM-RoBERTa
entrena sobre SST-2, y `SST2Dataset` (`helpers/datasets.py:114-131`) tokeniza
con `padding="max_length"`, `truncation=True`, `max_length=128`, **eagerly en
el constructor**, guardando un tensor de forma fija `(N, 2, 128)`.
`_load_sst2` declara `in_shape = (2, 128)`. **Todas las secuencias miden 128.**

**Sí puede haber una recompilación, por otra causa.** `training.py:302` llama
`torch.compile(model, mode=mode)` **sin pasar `dynamic=`**, o sea con el default
de PyTorch: la primera compilación se especializa en la forma vista, y cuando
aparece otra la guarda falla, Dynamo marca esa dimensión como dinámica y
recompila una vez; de ahí en más no vuelve a recompilar por tamaño de lote. La
forma distinta la trae el último *minibatch* de cada época, porque el camino
genérico usa `drop_last=False` (`training.py:246`).

Es **una sola** recompilación por job, no una por época, y afecta a **todo job
cuyo conjunto de entrenamiento no sea múltiplo del tamaño de lote** ---casi
todos---. No singulariza a XLM-RoBERTa: los otros dos modelos de E17 están en
la misma situación. Y explica por qué el Modelo Unificado no la tiene: con
`drop_last=True` no hay lote impar.

*(Procedencia: el comportamiento de Dynamo está afirmado de conocimiento, no de
fuente. Verificado en código: que no se pasa `dynamic=`, y los dos valores de
`drop_last`. Si esto llegara a entrar al texto, chequear contra la
documentación de PyTorch primero.)*

**Resuelto por C82**, que ya marca "quitar" ese mismo pasaje ---ahora con un
motivo más fuerte---. Y deja servido C29/C86: sacada esa oración, la única
razón que queda para las cargas heterogéneas es "no hay grafo conjunto que
optimizar porque los grupos son unitarios", que es la que se discute.

### H06 · Flags para revisar después

- **T08 se lleva el `0,16 %`.** Ese número vive sólo en `method.tex:1187`,
  dentro del pasaje que C37 marca "quitar". Que el Modelo Unificado descarta el
  último *minibatch* sobrevive en `prev_concepts.tex:121` y en la Proposición
  del apéndice, pero **cuánto cuesta** desaparece. Además el resaltado arranca
  a mitad de oración y dejaría un guión colgando: es un corte que pide costura,
  así que **no se aplica como trivial sin consultar**.
- **Perfiles de E17.** `helpers/experiments.py:318` avisa: *"The VRAM/RAM
  profiles in ram_profiles.json are PLACEHOLDERS: re-profile on an A100 before
  running E17."* Si siguen siendo placeholders, son la entrada del estimador de
  concurrencia para E17. Verificar cuando se toque D13/C34.
### C80 — **DECIDIDO** (y resuelve H07 en §5.8)

**Dónde:** `paper/src/experiments.tex:1417-1432` · Cap. 5 · §5.8 · bloque
**"Una salvedad sobre la columna del Modelo Unificado"**. C80 es su primer
párrafo; **C81 es el segundo** (el de la ablación sobre L4). Entre los dos se
llevaban el bloque entero. §5.8 (`:1313-1485`) es prosa corrida con sólo dos
bloques titulados: éste y `:1461` (que es C83).

**La tensión que apareció.** La objeción es correcta ---lo de *streams* está
repetido de §4.5---, pero borrar el bloque dejaba a §5.8 declarando **cero**
salvedades sobre una columna que tiene **dos**, y la que se iba era la única
medida. La salida fue **cambiar la salvedad**: sale la de *streams* (repetida y
acotada) y entra la del modo (H07: nunca dicha, sin acotar).

- [x] **C80** · p80 · > "Su cociente mezcla entonces dos cambios, +compilación
      y −streams, y están completamente confundidos" · 💬 no mencionaría esto,
      estuvo mencionado en la explicación de modelo unificado

      **Cambio:** borrar el bloque titulado y cerrar con esto el párrafo
      anterior (el que termina en "…le separa todavía más la curva de memoria
      de las otras dos"). Sin título, ~60 palabras contra las ~180 de hoy.

      ```latex
      [...] y por qué le separa todavía más la curva de memoria de las
      otras dos. Conviene leer esa columna con una salvedad: como se
      explicó al presentar su rama \emph{compile}
      (\S\ref{sec:method:unified}), el Modelo Unificado es el único
      que captura el paso en un grafo, de modo que su cociente mezcla
      compilar con un ahorro por paso que las demás no recibieron y el
      banco no los separa.
      ```

      **Ojo al aplicar:** el párrafo anfitrión es el que C79 marca como "también
      muy pesado". Se tocan juntos.

- [x] **C81** · p80 · 💬 no hablaría sobre ablación aquí
      **Cambio:** borrar `:1425-1435` ---el párrafo de la ablación sobre L4,
      que termina en "…no sobre los *streams*"---. El párrafo siguiente ("El
      caso extremo se da en experimentos cortos…", `:1437`) **queda**.

*C96 se resolvió en D22: la enumeración de seis salvedades del Capítulo 6 se
borra entera, y esa era la primera de las seis.*

## D03 · La compilación en el secuencial: ¿una vez o K veces? — C19, C22 — **DECIDIDO**

**Dónde:** Cap. 4 Método. Las cuatro estrategias cierran con un bloque
**"Interacción con `torch.compile`"**: §4.2 secuencial (`method.tex:66`), §4.3
MPS (`:237`), §4.4 Ray (`:379`). El cuarto pasaje relevante está dentro de §4.5
Modelo Unificado (`:832`), en el argumento de por qué un grafo por *bucket*.

**Qué se verificó, contra el repo `fugue`:**

- `src/fugue/core/cli.py:289` borra `TORCHINDUCTOR_CACHE_DIR` **una sola vez
  por invocación** y sólo `if compile`. Su comentario (`:278-284`): *"The cache
  still warms WITHIN a run (shared across the group's jobs / actors); only
  cross-invocation reuse is eliminated."*
- `src/fugue/core/executors/seq.py:57` corre los $K$ jobs **en un único
  proceso** (list comprehension sobre `TrainingManager.train_one`), así que
  tampoco se pierde la caché en proceso.
- `src/fugue/core/campaign.py:9` confirma el diseño: un subproceso por celda,
  *"so compile warmup is measured cold"*.

**Conclusión: la afirmación de C19 no se sostiene.** El texto está bien, y su
última frase ---"lo que sí arranca en frío es cada corrida, porque el proceso
es nuevo"--- ya cubría la preocupación.

- [x] **C19** · p30 · > "los K jobs de un grupo homogéneo pagan la compilación
      una vez y no K" · 💬 habría que revisar esto, porque si limpiamos caché
      luego de cada corrida secuencial, realmente lo está pagando K veces
      **Cambio:** ninguno. Verificado contra el código: la caché se limpia por
      invocación, no entre jobs.
- [x] **C22** · p32 · > "El warm-up de compilación se solapa temporalmente con
      el de los otros procesos activos" · 💬 revisar esto según si modificamos
      lo que decimos sobre compile en baseline
      **Cambio:** ninguno. Dependía de C19, que no se mueve. "Cada proceso hijo
      compila su modelo de forma independiente" sigue siendo cierto: lo que
      cada proceso tiene propio es el grafo en memoria ---de ahí que el costo
      de compilar en memoria crezca con $K$ en §5.8---, no la caché en disco.

### Hallazgo: dos cláusulas falsas sobre la caché

Buscando C19 apareció otra cosa. `method.tex:76` y `:832` afirman que bajo MPS
y Ray cada proceso tiene **"su propia caché"**. El código hace exactamente lo
contrario, y a propósito ---`src/fugue/core/executors/mps.py:109`---:

> *"Sets memory fragmentation mitigation and **shared compilation cache so that
> concurrent MPS workers don't each recompile from scratch**."*

`mps.py:118-121` y `ray.py:66-69` prenden `TORCHINDUCTOR_FX_GRAPH_CACHE=1` y
heredan por `setdefault` el mismo `TORCHINDUCTOR_CACHE_DIR` que fija `cli.py`.
La caché es **compartida**.

La conclusión de `:832` ---"ninguno alcanza a aprovechar lo que compilaron los
demás"--- sigue siendo correcta, y la causa real ya está escrita en la misma
oración: **arrancan a la vez**. La cláusula falsa sobra.

Son **tres** sitios, no dos (`grep -rn "propia caché" paper/src/*.tex`):

- [ ] **H01** · `paper/src/method.tex:76` · Cap. 4 · §4.2 Ejecución secuencial
      **Cambio:** borrar "y cada uno con su propia caché". Queda:
      "…donde varios procesos compilan de forma simultánea."
- [ ] **H02** · `paper/src/method.tex:832` · Cap. 4 · §4.5 Modelo Unificado
      **Cambio:** borrar "cada uno con su propia caché,". Queda:
      "…los procesos arrancan a la vez y compilan en paralelo, de modo que
      ninguno alcanza a aprovechar lo que compilaron los demás;"
- [ ] **H08** · `paper/src/conclusions.tex:57` · Cap. 6 · bloque "Lo que no se
      ve mirando solo el tiempo" (`:46`), **tercera** de las tres
      observaciones. Es el más grave de los tres: la afirmación falsa aparece
      acá como hallazgo de cabecera.
      **Cambio:** borrar "cada una con su propia caché,". Queda:
      "…encarece el tiempo en las estrategias basadas en procesos ---que
      compilan todas a la vez, sin que ninguna aproveche lo que compilaron las
      demás--- y lo abarata en la que compila…"

En los tres la causa verdadera ---que arrancan a la vez--- ya está escrita en
la misma oración. Net −15 palabras, sin agregar nada: los tres son borrados y
se aplican con los triviales.

## D04 · Spoilers de resultados en la introducción — C03, C04

Depende de D03 y D20: qué afirmación queda en pie es lo que define si se puede
adelantar algo y qué.

**Dónde:** `paper/src/introduction.tex` · Cap. 1 · dentro de la lista de
contribuciones: C03 en la **contribución 2** (`:92-99`) y C04 en la
**contribución 3** (`:107-111`).

**Contexto:** la frase de C03 es el resultado de una corrección de una sesión
anterior ---la nota sobre `conclusions.tex:80` quedó obsoleta: ese pasaje ya
cambió y hoy habla de la holgura de VRAM---.

**Hay algo más que el spoiler.** "Lo que la estrategia cambia es el punto de
equilibrio" es exactamente la atribución que **H07** acaba de quitar de §5.8.
Si sale de ahí, no puede quedarse en la introducción.

Sobre estas dos líneas ya caen **T01/T02** y **H03**, así que se tocan igual.

- [x] **C03** · p11 · > "la compilación es un costo fijo que se amortiza con la
      duración del entrenamiento" · 💬 este 'spoiler' de resultados no me
      parece apropiado
- [x] **C04** · p11 · > "Esa ablación identifica además una mejora aplicable al
      diseño original… rinde 1.47× con un 33 % menos de energía" · 💬 lo mismo
      que antes

      **Cambio (los dos):** las contribuciones enuncian el aporte y lo que se
      descubrió que nadie había mirado; las cifras quedan para los capítulos.
      Resuelve de paso la atribución de H07 sin tener que tocarla aparte.

      ```latex
      % contribución 2
      [...] Se evalúa cada estrategia con y sin compilación, un
      cruce que ningún trabajo previo estudia y que revela que
      compilar no es una mejora uniforme sino un costo fijo cuya
      conveniencia depende de cuánto dure el entrenamiento.

      % contribución 3
      [...] Esa ablación identifica además una mejora aplicable al
      diseño original: la asignación de un \emph{stream} CUDA por
      \emph{bucket}, que el \emph{paper} no contempla en ningún
      momento.
      ```

      Se van "por un factor de cinco", "1.47×", "un 33 % menos de energía" y la
      atribución del punto de equilibrio a la estrategia.

## D05 · El tope de SMs en MPS — C20, C21, C94

Tres apariciones del mismo tema: §4.3, el sondeo, y la salvedad del Capítulo 6.

**Dónde:** `method.tex:197-228` · Cap. 4 · §4.3 Ejecución con MPS · bloque
**"Partición de SMs por proceso"**, y su eco en `conclusions.tex:108-113`
(C94).

**Lo que pedías revisar en C21 ya está como querías.** El barrido del tope
**no** es una línea futura propia: vive dentro de la segunda,
"Caracterización del techo de aprovechamiento" (`conclusions.tex:243-247`):

> *"El barrido del tope de multiprocesadores por cliente que MPS impone ---que
> §4.3 deja planteado--- **es el mismo problema por el otro lado**: aquél
> pregunta cuántos trabajos entran, éste cuánto cuesta el reparto entre los que
> ya entraron."*

El que desentona es §4.3, que dice "queda como **línea futura**" como si fuera
una propia. Aplica la regla de [[limitacion-no-es-trabajo-futuro]]: declarar un
límite no deja deuda.

**Y para C20:** las cargas heterogéneas (E16, E17) corrieron **sólo bajo el
Modelo Unificado** ---la tabla de ablación no tiene ninguna fila de MPS para
ellas---. El tope nunca se probó con clientes de tamaños dispares, que es justo
donde repartir $\lfloor 100/k^* \rfloor$ en partes iguales sería discutible.

- [x] **C20** · p31 · > "con el tope, ningún cliente puede monopolizar los SMs"
      · 💬 esto tiene sentido para estrategias homogéneas, no heterogéneas, que
      igualmente estas no fueron probadas bajo MPS, quizás estaría bueno
      notarlo

      **Cambio:** notar el supuesto y el alcance. ~+25 palabras.

      ```latex
      La razón de fijarlo es hacer explícito y uniforme el nivel de
      concurrencia, en línea con el criterio del estimador, que razona
      en términos de $k^*$ ranuras equivalentes
      (\S\ref{sec:method:estimator}): con el tope, ningún cliente
      puede monopolizar los SMs y estirar el tiempo de completitud del
      grupo. El reparto en partes iguales supone clientes comparables,
      que es el caso de las cargas homogéneas; las heterogéneas no se
      ejecutaron bajo MPS (\S\ref{sec:exp:design}).
      ```

- [x] **C21** · p31 · > "el tope no es una reserva… el barrido completo de la
      configuración por defecto queda como línea futura" · 💬 lo plantearía de
      otra manera; el mini experimento sin tope en párrafo aparte, y no como
      GRAN línea de trabajo futuro por sí sola sino dentro de un grupo de
      puntos a investigar (revisá si es así)

      **Cambio:** partir en dos párrafos ---el sondeo queda aparte, como
      pedías--- y cerrar declarando el límite en vez de anunciar una línea
      futura.

      ```latex
      El tope no es una reserva: la capacidad que un proceso pequeño
      no utiliza no se redistribuye entre los demás, de modo que queda
      ociosa. Y se vuelve estrecho a medida que crece $k^*$: con tres
      clientes cada uno dispone del 33\,\% de los SMs, pero con los
      quince de E06 apenas del 6\,\%.

      Las métricas de la campaña no permiten decidir si ese límite
      llega a apretar ---la utilización que reporta NVML es temporal y
      no mide ocupación de SMs (\S\ref{sec:exp:setup})---, de modo que
      se lo sondeó aparte: una corrida sin tope en tres experimentos,
      entre ellos el de mayor concurrencia, no arrojó diferencias de
      tiempo por encima de la variabilidad entre repeticiones. Es una
      corrida por celda y no tres, así que descarta un efecto grande y
      no uno chico.
      ```
- [x] **C94** · p95 · > "sus clientes corren con el tope… y el barrido completo
      queda pendiente" · 💬 luego de definir si lo mencionamos o no en 4.3
      vemos si queda o no esto

      **Dónde:** `conclusions.tex:108-113` · Cap. 6 · bloque Limitaciones, en la
      parte que **sobrevive** al borrado de la enumeración de seis salvedades.

      **Cambio:** conservar la salvedad ---que los resultados de MPS salen de
      una configuración distinta de la predeterminada es algo que el lector
      debe saber--- y cambiar "queda pendiente" por la remisión a la línea que
      sí lo contiene.

      ```latex
      [...] El sondeo reportado ahí descarta un efecto grande pero no
      uno chico; medirlo entra en la caracterización del techo que
      plantea \S\ref{sec:conclusions:future}.
      ```

      **⚠ Al aplicar:** la sección "Trabajo futuro" (`conclusions.tex:190`)
      **no tiene `\label`**. Hay que agregarle
      `\label{sec:conclusions:future}` o la referencia rompe.

## D06 · HFTA: ¿reescribe operadores? — C14 — **DECIDIDO**

**Dónde:** `paper/src/prev_concepts.tex:341` · Cap. 3 Conceptos previos ·
§3.6 "Fusión de modelos en un único contexto" · bloque **Fusión horizontal**,
primero de tres (los otros: Pérdida fusionada :357, Streams :364).

**Qué se verificó, contra `docs/papers/HFTA.pdf`:**

- HFTA **sí es PyTorch**: "Even though we choose PyTorch as our prototyping DL
  framework"; "HFTA is a new DL framework extension library".
- HFTA **no** te hace escribir los operadores fusionados: "to relieve the DL
  researchers and practitioners from the need to implement any horizontally
  fused operators themselves". Lo que derivan a mano son las **reglas de
  fusión** (su Apéndice B): `Conv2d` → conv agrupada con G = B×g, `Linear` →
  `baddbmm`, `BatchNorm1d` → BatchNorm con B×C canales.
- **Su motivo declarado**: que la fusión aterrice en primitivas ya optimizadas
  ---"mathematically equivalent to other well-optimized operators found in
  existing DL framework stacks"--- lo que les da GPU y TPU con el mismo código
  ---"applies to any hardware backends that the DL frameworks already
  support"---.
- Lo que sí exige es **escribir el modelo con sus capas**, que es lo que
  `related.tex:153` ya dice y lo que estaba bien recordado.
- **`vmap` aparece 0 veces en el paper.** No lo discuten ni lo descartan. Su
  tabla de software reporta PyTorch 1.6.0 / 1.7.0a0.
- La **restricción de estructura idéntica la pagan las dos**: HFTA parte de que
  "the models often have the same types of operators with the same shapes", y
  `related.tex:157` ya lo dice. No es un precio sólo de `vmap`.

**Qué estaba mal en el texto:** dos cosas, ninguna era una contradicción.

1. Sujeto colgado: "HFTA es la realización canónica…¶ En PyTorch se obtiene
   sin reescribir…". Al venir pegado a HFTA, el lector se lo atribuye a HFTA, y
   de paso la construcción "HFTA … / En PyTorch …" sugiere que HFTA no es
   PyTorch.
2. Diferenciador falso: "sin reescribir **los operadores** a mano" no distingue
   nada, porque HFTA tampoco te los hace escribir. El que distingue es **quién
   escribe la regla de batching**: ellos a mano, acá el framework.

- [x] **C14** · p26 · > "HFTA es la realización canónica de esta idea. En
      PyTorch se obtiene sin reescribir los operadores a mano" · 💬 tenía
      entendido que HFTA requería reescribir los modelos, y que nuestro enfoque
      no. Esto no contradice? o quizás está mal expresado

      **Cambio:** reemplazar los dos párrafos de `prev_concepts.tex:351-356`
      por uno solo (36 → 83 palabras):

      ```latex
      HFTA~\cite{hfta} es la realización canónica de esta idea: una biblioteca sobre
      PyTorch con la regla de \emph{batching} de cada operador derivada a mano, para
      que la fusión caiga en primitivas que cuDNN y XLA ya optimizan; a cambio, el
      modelo se escribe con sus capas. Esas reglas hoy las trae el propio PyTorch, y
      \texttt{vmap} (\S\ref{sec:prev:pytorch}) las aplica sobre módulos sin
      modificar ---HFTA las derivó, presumiblemente, porque esas transformaciones
      son posteriores---. La restricción es la misma para las dos: los $K$
      sub-modelos deben compartir estructura.
      ```

      Decisiones tomadas dentro del cambio:
      - "una biblioteca **sobre PyTorch**" — mata el malentendido de framework.
      - Se dice el porqué de cada lado: el de ellos está **citado** (primitivas
        cuDNN/XLA); el de acá es que PyTorch ya trae las reglas.
      - La cronología entra **marcada como suposición** ("presumiblemente"),
        porque HFTA no la sostiene. Se avisó el riesgo y se decidió incluirla.
      - La restricción queda **compartida**, no como precio de `vmap`.
      - Sin "Acá" ni primera persona: §3.6 está escrita a nivel de concepto y
        atribuye al Modelo Unificado **una sola vez, en su cierre** (:377,
        "El Modelo Unificado de esta tesina (§4.5) combina los tres
        mecanismos"). El bloque no debe adelantarlo.

**Hallazgo que se lleva D09:** el bloque de *Streams* (:369) dice "**Acá** el
solapamiento no requiere MPS", rompiendo el mismo registro. Y la respuesta a
C15 puede ser que la atribución **ya está hecha** en el cierre de §3.6.

## D07 · ¿Cuántas son? Baseline más tres, o cuatro estrategias — C16, C17, C35

El documento cuenta "cuatro" en lugares donde el baseline no participa. Una
convención, varias apariciones. T21 ya tiene la redacción dictada.

- [x] **C16** · p29 · > "la carga heterogénea sólo se ejecuta bajo él… de modo
      que esa combinación no participa de la comparación" · 💬 no se entiende

      **Dónde:** `method.tex:10-14` · Cap. 4 · §4.1 "Organización del
      *framework*".

      **El problema no es el conteo sino una causalidad invertida.** Dice "el
      Modelo Unificado vectoriza sub-modelos de igual estructura, **y** la
      carga heterogénea sólo se ejecuta bajo él", como si lo primero explicara
      lo segundo ---cuando vectorizar estructuras iguales sugeriría justo lo
      contrario---. El motivo real es otro: la carga heterogénea es la de
      referencia de UnifiedNN y es lo que mide la ablación.

      **Cambio:** separar la decisión de su motivo y sacar la cláusula de
      vectorización, que §4.5 ya explica.

      ```latex
      Ambas dimensiones son en principio intercambiables, con una
      excepción: la carga heterogénea se ejecuta sólo bajo el Modelo
      Unificado, porque es la carga de referencia de su trabajo
      original y lo que el estudio de ablación mide
      (\S\ref{sec:exp:ablation}). Esa combinación queda entonces fuera
      de la comparación entre estrategias.
      ```

- [x] **C17** · p29 · > "el framework que los ejecuta a los cuatro bajo el
      mismo protocolo" · 💬 no se entiende. A los 4? entiendo que estrategias,
      pero la secuencial ni se nombra

      **Dónde:** `method.tex:36-38` · Cap. 4 · §4.1.

      **Verificado:** el párrafo habla de MPS, Ray y el Modelo Unificado
      ---tres--- y después dice "a los cuatro". El cuarto es el secuencial, que
      **no se nombra en ningún momento** del párrafo.

      **Cambio:**

      ```latex
      Y el \emph{framework} que ejecuta a las tres bajo el mismo
      protocolo que a la ejecución secuencial ---el agrupamiento por
      \emph{buckets}, el estimador de concurrencia y el esquema de
      métricas--- es propio.
      ```

- [x] **C35** · p43 · > "cuatro estrategias pasan por él" · 💬 entiendo que
      baseline no, no tiene sentido

      **Dónde:** `method.tex:1080` · Cap. 4 · §4.6 "Estimación de la
      concurrencia admisible".

      **El párrafo se contradice a sí mismo en seis líneas:**

      > `:1080` ---"El estimador es uno solo y **las cuatro estrategias pasan
      > por él**"
      >
      > `:1085` ---"Y **la ejecución secuencial no lo consulta**: su
      > concurrencia es uno por definición."

      **Cambio:** `"las cuatro estrategias pasan por él"` → `"las tres
      estrategias concurrentes pasan por él"`. La oración de `:1085` queda, que
      es la que explica por qué el secuencial no.

## D08 · Trabajos relacionados: qué se difiere al Capítulo 4 — C05, C08

Un criterio único para todo el capítulo 2.

- [x] **C05** · p15 · > "pero se trata en detalle en el Capítulo 4 porque es
      una de las estrategias evaluadas y no un trabajo con el que se contrasta"
      · 💬 por qué acá decimos esto, y en MPS sí la describimos brevemente?

      **Dónde:** `related.tex:73-75` · Cap. 2 · §2.2 "Planificación y gestión de
      recursos". **Es la misma oración que C06**, así que el cambio los
      absorbe a los dos.

      **La inconsistencia es real y precisa.** `related.tex:7-21` describe a MPS
      en una oración ---qué es, qué hace, sin modificar el código--- y difiere
      el mecanismo: *"El mecanismo se detalla en §3.4"*. A Ray no se lo
      describe, y se lo difiere al **Capítulo 4** con el argumento de que "es
      una de las estrategias evaluadas" ---que **también vale para MPS**, y MPS
      se describe igual---. Asimetría extra: MPS se difiere a *conceptos
      previos* y Ray a *método*, cuando §3.5 "Arquitectura de Ray" es el
      paralelo exacto de §3.4.

      **Cambio:** simetría con MPS ---una oración de qué es, detalle a §3.5---.
      Incluye ya la decisión de nomenclatura de D01.

      ```latex
      Los sistemas de esta familia deciden \emph{cuándo} y \emph{con
      cuánta memoria} corre cada entrenamiento. Ray~\cite{ray,
      raytune} pertenece también a ella: un \emph{framework} de
      ejecución distribuida que reparte los \emph{jobs} entre actores
      según los recursos que cada uno declara, sin modificaciones al
      código de usuario. Su arquitectura se detalla en
      \S\ref{sec:prev:ray}, y la estrategia que se evalúa sobre ella
      en \S\ref{sec:method:ray}.
      ```

- [x] **C08** · p17 · > "Ni la vectorización ni la separabilidad del gradiente
      bajo pérdida fusionada son aportes de este trabajo" · 💬 estamos
      mezclando trabajos relacionados con implementación y resultados

      **Dónde:** `related.tex:163-176` · Cap. 2 · §2.3 "Unificación de modelos a
      nivel de *framework*".

      **Verificado: §2 está duplicando el apéndice.** El argumento técnico de
      `:169-172` ---"HFTA reconstruye el gradiente y da por sentado que con eso
      la trayectoria coincide, cuando el paso tiene términos que el gradiente
      no gobierna"--- ya está en `appendix.tex:273-275`: *"Ese trabajo sostiene
      que… Reconstruir el gradiente no alcanza: la trayectoria la…"*.

      **Cambio:** §2 conserva el posicionamiento ---qué no es aporte propio y
      qué dejan abierto los previos--- y manda el desarrollo al apéndice.
      ~−45 palabras.

      ```latex
      Ni la vectorización ni la separabilidad del gradiente bajo
      pérdida fusionada son aportes de este trabajo: la documentación
      de PyTorch recomienda las mismas primitivas para evaluar un
      ensamble~\cite{pytorch_ensembling}, y HFTA deriva la
      separabilidad para su fusión~\cite{hfta}. Lo que ninguno de los
      dos cubre es el paso completo ---el tutorial se detiene en las
      predicciones, y HFTA razona sobre el gradiente---; el
      Apéndice~\ref{sec:apx:algebra} establece las condiciones que
      faltan.
      ```

**Dato para C109 (D23):** el apéndice se referencia **5 veces**, no 2 ---
`method.tex:683` y `:966`, `experiments.tex:1137`, `related.tex:173`, y el
anuncio de `struture.tex:30`---. Cuatro son sustantivas.

## D09 · Qué es de esta implementación y qué es heredado — C11, C15, C103

**C11 y C15 son el mismo defecto en dos secciones:** conceptos previos
nombrando la implementación. Se aplica la regla que ya fijó **D06**: §3 explica
el mecanismo y la atribución al Modelo Unificado se hace **una vez por sección,
al final**. En §3.6 ese cierre ya existe (`:377`, "El Modelo Unificado de esta
tesina (§4.5) combina los tres mecanismos").

- [x] **C11** · p22 · > "Una optimización adicional habilitada por
      torch.compile en la rama de compilación del Modelo Unificado" · 💬 por
      qué solo en modelo unificado?

      **Dónde:** `prev_concepts.tex:112` · Cap. 3 · §3.3, bloque **CUDA
      Graphs**.

      **La respuesta a la pregunta ya la da C28:** sólo el unificado usa
      `reduce-overhead`, porque reescribe el paso de entrenamiento mientras las
      otras tres toman los modelos como están. Y **H04** ---el bloque nuevo
      sobre los modos--- va dos párrafos antes, así que la explicación queda
      dada antes de llegar acá.

      **Cambio:** apoyarse en H04 y sacar el adelanto.

      ```latex
      \textbf{CUDA Graphs.} Lo que el modo \texttt{reduce-overhead}
      agrega son los \emph{CUDA Graphs}~\cite{cuda_graphs}.
      ```

- [x] **C15** · p26 · > "Pérdida fusionada… Streams para cargas heterogéneas…"
      · 💬 esto que es más específico de nuestra implementación, te parece
      nombrarlo? decimos que es de nuestra implementación?

      **Dónde:** `prev_concepts.tex:357-375` · Cap. 3 · §3.6, bloques *Pérdida
      fusionada* y *Streams*.

      **La respuesta es que sí, ya lo decís** ---en el cierre de §3.6
      (`:377`)---. Lo que rompe el registro es un "Acá" suelto en el bloque de
      *Streams*.

      **Cambio:** `"Acá el solapamiento no requiere MPS"` → `"El solapamiento
      no requiere MPS"`.

- [x] **C103** · p96 · > "—no porque la carga lo impida, sino porque esta
      implementación no lo comparte entre pliegues—" · 💬 es defecto
      estructural o de la implementación?

      **Dónde:** `conclusions.tex:171-172` · Cap. 6 · bloque **Cierre**.

      **Ni una cosa ni la otra, y el texto subestima.** `unified.py:949` decide
      `shared_loader = all(j.split.same_partition_as(ref.split) for j in jobs)`,
      y en validación cruzada los pliegues no comparten partición. El motivo de
      fondo: en K-fold cada muestra queda fuera del entrenamiento de
      exactamente un pliegue, así que **la intersección de los $K$ conjuntos de
      entrenamiento es vacía** y no existe un lote válido para los $K$
      sub-modelos a la vez. Compartir el *loader* sería posible ---sacando
      lotes del dataset completo y enmascarando por sub-modelo--- pero dejaría
      a cada uno con un tamaño de lote efectivo distinto en cada paso.

      O sea: la carga **sí impone algo**, aunque no una imposibilidad absoluta.

      **Cambio:**

      ```latex
      [...] en validación cruzada cada pliegue lleva su propio
      \emph{pipeline}, y ahí su ventaja se achica ---los pliegues no
      comparten un lote común, de modo que compartir el \emph{loader}
      exigiría enmascarar por sub-modelo y aceptar tamaños de lote
      efectivos desiguales---.
      ```

## D10 · Conceptos previos: DataLoader y throughput — C09, C10

**Dónde:** los dos en `paper/src/prev_concepts.tex` · Cap. 3 · **§3.2 "Huella
de memoria del entrenamiento"** (`:57`), y los dos desentonan ahí por motivos
distintos: C09 (`:80-86`) habla de cuello de botella de CPU y contención de
núcleos sin mencionar memoria, y C10 (`:88-92`) define una métrica de
rendimiento que no tiene relación con la huella.

- [x] **C09** · p21 · > "La carga de datos se vuelve un cuello de botella…
      varios procesos trabajadores (workers)" · 💬 intentaría ser más claro de
      cómo esto pega en la huella de memoria

      **Verificado en `fugue`** ---`helpers/hardware.py:175-176`---:

      > *"Each DataLoader worker (forked process) holds its own copy of
      > transforms + batch buffer"*
      > `_WORKER_RAM_MB = 200  # ~200 MB per worker process overhead`

      Cada *worker* cuesta RAM del anfitrión porque al forkear se lleva su
      propia copia de las transformaciones y del *buffer* de lote. El estimador
      lo cuenta, junto con el lado de CPU (`WORKER_WEIGHT = 0.25` núcleos cada
      uno, `:338`). El párrafo hoy cuenta sólo la mitad de CPU.

      **Cambio:** agregar el mecanismo de memoria, **sin la cifra** ---los
      200 MB son una constante estimada de fugue, no una medición del banco---.

      ```latex
      La carga de datos se vuelve un cuello de botella si la GPU
      consume \emph{minibatches} más rápido de lo que la CPU los
      prepara; el \texttt{DataLoader} de PyTorch lo mitiga con varios
      procesos trabajadores (\emph{workers}). Cada uno es un proceso
      aparte, con su propia copia de las transformaciones y de los
      \emph{buffers} de lote, de modo que suma a la huella de RAM del
      anfitrión lo que descarga de la GPU. En ejecución concurrente
      los \emph{workers} de los \emph{jobs} activos compiten además
      por los mismos núcleos, y las dos cosas son restricciones que
      resuelve el estimador de concurrencia
      (\S\ref{sec:method:estimator}).
      ```

- [x] **C10** · p21 · > "métrica natural de rendimiento es el throughput…
      throughput agregado" · 💬 esto para mí no va acá, no tiene sentido

      **Verificado:** §4.7 **lista** "*throughput* agregado" entre las métricas
      de grupo (`method.tex:1161`) pero **no lo define**. Borrarlo de §3.2 sin
      más lo dejaría sin definición en todo el documento.

      **Cambio:** borrar `prev_concepts.tex:88-92` y mudar la definición a
      `method.tex:1161`, como glosa inline donde la métrica se usa.

      ```latex
      [...] \emph{throughput} agregado ---la suma de muestras por
      segundo de todos los \emph{jobs} activos---, energía total
      consumida [...]
      ```

      **Al aplicar:** T08 corta en `method.tex:1183`, cerca de ahí. Se tocan
      juntas.

## D11 · Las cuatro extensiones del Capítulo 4 — C24, C25

C25 pide una reorganización concreta: numerar 1–4 y bajar el resto a bullets
dentro de la numerada.

**Dónde:** `paper/src/method.tex:461-901` · Cap. 4 · §4.5 Modelo Unificado.

**El orden real de la sección confirma las dos objeciones:**

| línea | bloque | ¿extensión? |
| --- | --- | --- |
| `:461` | "Las **cuatro extensiones descritas a continuación**…" | ← **C24** |
| `:464` | Agrupación por homogeneidad | **no** |
| `:517` | Máscara de época | **no** |
| `:547` | "Extensiones sobre el *paper* original" ← la intro real | — |
| `:557` | **vmap** | 1 |
| `:658` | Precisión mixta | **no** |
| `:672` | Por qué fusionar no acopla | **no** |
| `:689` | La condición que impone `vmap` | **no** |
| `:738` | **Streams** | 2 |
| `:820` | **Compile** | 3 |
| `:860` | **Fused loss** | 4 |

**Hallazgo: los tres bloques intercalados son los tres sobre `vmap`.**
Precisión mixta cierra con *"al atravesar la vectorización deja de funcionar.
Es el objeto del apartado siguiente"*, y los otros dos son explícitamente sobre
`vmap`. Así que van como sub-puntos **de la extensión 1**, no sueltos.

**Y §4.5 ya tiene el patrón:** después de las extensiones dice *"Las tres
piezas que siguen no son extensiones y no entran en la ablación"* (`:921`).
Falta aplicarlo a las intercaladas.

- [x] **C24** · p35 · > "Las cuatro extensiones descritas a continuación
      abordan directamente las tres" · 💬 decimos esto y arrancamos con
      agrupación y máscara de época que no son las extensiones

      **Cambio:** anunciar los dos mecanismos primero ---que es lo que `:517`
      ya afirma por su cuenta ("Dos de las extensiones dependen de un…")---.

      ```latex
      [...] con un \emph{overhead} que crece con $K$. Dos mecanismos
      del diseño sostienen lo que sigue ---el agrupamiento por
      homogeneidad y la máscara de época--- y se describen primero;
      sobre ellos, las cuatro extensiones abordan directamente las
      tres carencias.
      ```

- [x] **C25** · p36 · > "Precisión mixta. El entrenamiento en precisión mixta
      (§3.2) está activado en todos los experimentos" · 💬 no me parece
      correcto mencionarlo aquí… las extensiones deberían estar numeradas del 1
      al 4. Esto, el acoplamiento y la condición de vmap deben quedar como
      bullets dentro de la lista numerada

      **Cambio:** numerar las cuatro extensiones y anidar los tres bloques
      intercalados bajo la primera, con un renglón de entrada.

      ```
      \textbf{Extensiones sobre el paper original.}  [intro igual]

      1. vmap (intra-bucket)
           Tres condiciones gobiernan cuándo la vectorización es válida:
           - Por qué fusionar no acopla a los sub-modelos
           - La condición que impone vmap
           - Interacción con la precisión mixta
      2. Streams     (inter-bucket, rama streams)
      3. Compile     (intra-bucket, rama compile)
      4. Fused loss  (intra-bucket, ambas ramas)
      ```

      Las cuatro quedan contiguas y numeradas, y los tres apartados dejan de
      leerse como si fueran extensiones.

      **Al aplicar:** C26/C27 y C28 reescriben el bloque 3 (*Compile*), y C29
      reescribe "Cuáles de estas extensiones habrían servido" (`:903`). Se
      tocan en la misma pasada.

## D12 · Afirmaciones que piden respaldo — C18, C31

Las dos piden lo mismo: una afirmación general que hoy no está acotada ni
citada.

- [x] **C18** · p30 · > "Esta estrategia representa el comportamiento habitual
      de quien entrena múltiples modelos sin adoptar ningún mecanismo de
      compartición explícito" · 💬 me gustaría ver si esto se puede
      medir/referenciar de alguna forma fácil. Quizás mencionando que en
      librerías comunes de NNs no hay formas fáciles de hacer concurrencia

      **Dónde:** `method.tex:50-56` · Cap. 4 · §4.2 Ejecución secuencial.

      **El respaldo existe y es un trabajo que la tesina ya cita.** HFTA:

      > *"instead of **the common practice** (Li, 2020) of running each job with
      > a single model on a separate accelerator"*
      >
      > *"(1) **Serial**: each training job is executed on a single
      > accelerator. **This scheme is employed by most hyper-parameter tuning
      > frameworks** (Weights&Biases, 2020; Li, 2020)."*
      >
      > *"single-accelerator training jobs can dominate the cluster-wide
      > resource consumption when launched repetitively […] while **severely
      > under-utilizing the hardware**"*

      Su *baseline* "Serial" es exactamente la ejecución secuencial de acá, y
      lo atribuye **con cita** a los *frameworks* de HPO.

      **Cambio:** ~+20 palabras.

      ```latex
      Esta estrategia representa el comportamiento habitual de quien
      entrena múltiples modelos sin adoptar ningún mecanismo de
      compartición explícito: simplemente itera sobre la lista de
      \emph{jobs} y llama al ciclo de entrenamiento para cada uno. Es
      lo que HFTA~\cite{hfta} identifica como la práctica común y
      atribuye a la mayoría de los \emph{frameworks} de búsqueda de
      hiperparámetros.
      ```

- [x] **C31** · p41 · > "SGD, Adam y AdamW cumplen" · 💬 son los únicos
      optimizadores existentes? qué pasaría si usamos uno que no lo cumple?

      **Dónde:** `method.tex:962-968` · Cap. 4 · §4.5, bloque **"Gestión de
      optimizadores"**.

      **De dónde sale la condición.** La ruta vectorizada apila los parámetros
      de los $K$ sub-modelos y corre **un único optimizador** sobre un tensor
      cuyas filas son sub-modelos distintos. Para que eso equivalga a $K$
      optimizadores independientes, la regla tiene que actuar coordenada por
      coordenada; si mira el tensor entero ---como las de normalización por
      capa--- la fila $i$ deja de avanzar como avanzaría aislada. **No es una
      limitación suelta: es la condición de correctitud de esa ruta**, y el
      texto ya la encuadra así.

      **Alcance: sólo la ruta vectorizada del Modelo Unificado.** La no
      vectorizada tiene $K$ optimizadores reales, y seq/MPS/Ray construyen uno
      por *job*. El framework lo dice en su propio mensaje de error
      (`helpers/optimizers.py:49-53`): *"the unified model cannot train K
      sub-models with it. **Use another executor**, or register one"*.

      **Respuestas a las dos preguntas:** no son los únicos ---la condición es
      sobre la regla, no una lista; los built-ins son `sgd`, `adam`, `adamw` y
      se pueden registrar más---, y **no se rompe nada**: el ejecutor unificado
      rechaza por nombre los que no traen forma apilada en lugar de
      vectorizarlos mal. LARS y LAMB no están implementados ni se evaluaron.

      **Cambio:** mínimo, sólo nombrar la familia que no cumple. ~+10 palabras.

      ```latex
      [...] no es la existencia de $K$ optimizadores sino que la regla
      de actualización sea puntual en cada coordenada, condición que
      cumplen SGD, Adam y AdamW y que rompen las de normalización por
      capa como LARS o LAMB. La demostración está en el
      Apéndice~\ref{sec:apx:algebra}
      (Lema~\ref{lem:apx:pointwise}), junto con las reglas que no la
      cumplen y que por lo tanto exigirían volver a la primera ruta.
      ```

## D13 · El estimador de concurrencia — C34

**Dónde:** `paper/src/method.tex:1044-1131` · Cap. 4 · **§4.6 Estimación de la
concurrencia admisible**, entera. **810 palabras.**

**Reparo sobre "no es tan relevante":** el último bloque (`:1119-1130`) no es
relleno, es una **salvedad sobre los resultados principales**:

> *"el desempate del optimizador devolvía todos los núcleos disponibles sin
> contrastarlos contra la RAM: sus corridas usaron **ocho workers de DataLoader
> donde MPS y Ray recibieron entre uno y cinco**, y en E06 la relación es de
> ocho contra uno. […] Afecta a **162 de las 504 filas registradas**, todas del
> Modelo Unificado, y conviene tenerlo presente al leer su margen sobre las
> otras dos en los experimentos donde la brecha es mayor, **E06 y E15**."*

E06 es el caso donde el Modelo Unificado gana por casi seis veces y E15 donde
compilar le rinde 2.25×: la sección toca los dos números más citados de la
tesina.

- [x] **C34** · p42 · > "Estimación de la concurrencia admisible" · 💬
      intentaría ser más conciso y claro en esta sección, no es tan relevante y
      quedó texto pesado para el lector

      **Cambio:** comprimir lo operativo y dejar intactas las salvedades.
      ~810 → ~550 palabras.

      **Se aprieta:**
      - La restricción de CPU (ítem 2 del `enumerate`): la fórmula queda, el
        desglose de pesos ---medio núcleo, un cuarto, sobresuscripción de
        $2\times$--- se resume en una línea.
      - Perfilado de VRAM (`:1098-1101`) y alcance sin perfil (`:1111-1117`):
        de dos párrafos a uno.
      - RAM medida vs. supuesta (`:1103-1109`): se va el "412 de las 414
        corridas", queda que el término por *worker* no se midió.

      **Se conserva, intacto:**
      - *"Los pesos son fijos y no se midieron: son la parte más gruesa de la
        heurística"*.
      - *"no un óptimo: nada garantiza que maximizar $k$ minimice el tiempo del
        grupo"*.
      - El bloque entero de la asimetría de *workers* (`:1119-1130`).

      **Al aplicar:** C35 ya corrige `"las cuatro estrategias pasan por él"` →
      `"las tres estrategias concurrentes"` en `:1080`, dentro de esta misma
      sección.

**H06 despejado (perfiles de E17):** `registry/ram_profiles.json` tiene números
medidos y diferenciados para los tres modelos de E17 en L4 ---4576 MB de VRAM
para XLM-RoBERTa, 5335 para VGG16+CBAM, 416 para el transformer, con variantes
por estrategia y por compilación---. La nota `PLACEHOLDERS` de
`helpers/experiments.py:318` quedó desactualizada: es anterior al perfilado. La
afirmación de §4.6 ("todos los experimentos corren con perfil medido") se
sostiene.

## D14 · La sección de entorno y hardware — C38, C39, C40

Qué queda en la tabla de hardware y qué se dice en prosa. T09, T10 y T11 ya
borran tres pasajes de esta misma sección.

**Dónde:** `paper/src/experiments.tex:5-58` · Cap. 5 · **§5.1**, bloques
**Hardware** (`:5`), **Software** (`:19`) y **Protocolo de medición** (`:38`).

**Datos del banco** ---`runs/master_groups.csv`, las 504 corridas---:

| corridas | GPU | anfitrión | núcleos | VRAM |
| --- | --- | --- | --- | --- |
| 414 | Tesla T4 | Xeon @ 2.00 GHz | 8 | 15 360 MB |
| 72 | NVIDIA L4 | Xeon @ 2.20 GHz | 8 | 23 034 MB |
| **18** | **Tesla T4** | **Xeon @ 2.20 GHz** | 8 | 15 360 MB |

Los núcleos son **8 en las dos instancias**.

**La RAM se recuperó del historial de auditoría de GCP**, porque los CSV no la
registran. Las instancias de campaña fueron:

| | tipo de máquina | vCPU | RAM |
| --- | --- | --- | --- |
| **T4** (`tesina-t4*`, `tesina-a`, `tesina-od`, `fugue-t4-compile-rerun`) | `n1-standard-8` | 8 | **30 720 MB** |
| **L4** (`tesina-l4`) | `g2-standard-8` | 8 | **32 768 MB** |

Obtenido con `gcloud logging read 'protoPayload.methodName:"compute.instances.insert"'`
y confirmado con `gcloud compute machine-types describe`. Los 8 vCPU coinciden
con el `cpu_cores = 8` de los CSV. (`fugue-setup-test` y `fugue-smoke` son
`n1-standard-4` / `g2-standard-4` y no son corridas de campaña.)

**Dato lateral:** `fugue-t4-compile-rerun` se creó el 2026-09-08 en
`europe-central2-c` después de fallar en ~20 zonas por falta de capacidad. Es
la instancia de las 18 corridas a 2.20 GHz, y el nombre lo confirma: 3
repeticiones × 6 ensambles = 18.

**⚠ Las 18 corridas de T4 a 2.20 GHz** son exactamente la asimetría que declara
el pasaje que **T10 (C42) borra**. Si se aplica T10, esas 18 dejan de estar
declaradas en ningún lado del documento.

- [x] **C38** · p47 · > "las diferencias de hardware se limitan al modelo de
      GPU y al reloj del procesador anfitrión (Xeon a 2.00 GHz… 2.20 GHz…)" ·
      💬 por qué decimos esto aquí, va en hardware; además esa diferencia no es
      problema ya que en T4 y L4 se miden cosas distintas. Lo importante es
      decir qué usamos, y agregar núcleos y RAM si tenemos el dato
- [x] **C39** · p47 · > "El entorno es homogéneo entre las 504 corridas de
      ambas campañas¹" · 💬 decir aquí las versiones, no como nota al pie

      **Cambio (los dos):** tabla inline de instancias al final del bloque
      Hardware ---con el reloj donde corresponde y los núcleos agregados--- y
      la nota al pie subida al cuerpo de Software. Se cae la cláusula "las
      diferencias de hardware se limitan al modelo de GPU y al reloj…".

      ```latex
      \textbf{Hardware.} [prosa igual sobre T4 y L4]

      \begin{center}\small
      \begin{tabular}{@{} l l r r r @{}}
      \toprule
      \textbf{GPU} & \textbf{Anfitrión} & \textbf{Núcleos} &
      \textbf{RAM} & \textbf{VRAM} \\
      \midrule
      NVIDIA T4 & Xeon 2.00\,GHz & 8 & 30\,GB & 16\,GB \\
      NVIDIA L4 & Xeon 2.20\,GHz & 8 & 32\,GB & 24\,GB \\
      \bottomrule
      \end{tabular}
      \end{center}

      \textbf{Software.} El entorno es homogéneo entre las 504 corridas
      de ambas campañas: Python~3.13.15, PyTorch~2.11.0 (\texttt{cu130}),
      CUDA~13.0, \emph{driver} NVIDIA~610.57.04 y Ray~2.53.0. La energía
      se mide mediante NVML (\texttt{pynvml}, \S\ref{sec:prev:energy}).
      ```

      Tabla **inline, sin float**, por la misma razón que la de C54: dos filas
      no justifican un flotante y así no puede generar blanco.

- [x] **C40** · p48 · > "el coeficiente de variación entre esas tres corridas
      tiene una mediana del 1.5 % en tiempo…" · 💬 lo diría mucho más simple y
      conciso, no es relevante

      **Reparo:** los coeficientes **sí son relevantes** ---son la vara de
      ruido contra la que el capítulo lee todas sus diferencias, y lo invoca
      varias veces con "no se distinguen del ruido"---. Se aprietan, no se van.

      **Cambio:** se va la cola del 20 % y se acorta el resto. ~−25 palabras.

      ```latex
      La vara contra la que leer las diferencias que las tablas citen:
      sobre las 144 celdas de la campaña principal, el coeficiente de
      variación entre las tres repeticiones tiene una mediana del
      1.5\,\% en tiempo, del 1.6\,\% en energía y del 0.9\,\% en
      utilización. El pico de VRAM es la excepción, con un 6.2\,\%,
      porque no mide la huella de un modelo sino la marca de agua del
      asignador de PyTorch (\S\ref{sec:exp:vram}).
      ```

      **Al aplicar:** T09 (C41) ya borra la continuación de ese mismo pasaje
      ("y eso condiciona lo que puede afirmarse: con $n=2$…").

## D15 · El diseño de la grilla y cuánto se explica — C36, C44, C46, C49

- [x] **C36** · p44 · > "El segundo de esos conjuntos no es lo mismo en cada
      tipo de carga…" · 💬 por qué esta aclaración?

      **Dónde:** `method.tex:1148-1156` · Cap. 4 · §4.7 Métricas de evaluación,
      tras el bloque "Nivel de *job* individual". "El segundo de esos
      conjuntos" es el **de validación**.

      **Verificado: el pasaje es correcto.** Mapeo por carga
      (`core/workloads.py`):

      | carga | *split* | validación |
      | --- | --- | --- |
      | `ensemble` (`:311`) | **fixed** | = entrenamiento |
      | `cv` (`:359`) | **kfold** | pliegue reservado ✓ |
      | `multi_model` (`:478`) | **fixed** | = entrenamiento |
      | `hpo` (`:563`) | **holdout 0.2** | partición reservada ✓ |

      **Hallazgo: no usar validación en ensambles es una decisión del
      framework, no que no aplique.** `_fixed_split` devuelve
      `Split(None, None)` con el docstring *"The dataset's own train/test,
      **uncut**"* ---la intención era usar el conjunto de prueba propio del
      dataset, que CIFAR-10, CIFAR-100 y MNIST traen y los *loaders*
      construyen---. Pero `training.py:347` y `unified.py:1257` hacen
      `train_ds, _, n_classes, in_shape = get_dataset(...)` y lo **descartan**,
      y `training.py:355` pone `val_subset = train_subset` ("just for sanity
      check"). Había conjunto de prueba disponible y no se usó.

      Para lo que §5.7 hace ---verificar que el mismo cómputo da el mismo
      resultado bajo cada estrategia--- alcanza. **Se decidió no abrir el
      motivo en el texto.**

      **Cambio:** conservar, más corto, sin tocar el motivo. ~75 → ~45
      palabras.

      ```latex
      Ese segundo conjunto no significa lo mismo en cada tipo de
      carga: en validación cruzada y en HPO es la partición reservada
      y mide generalización, mientras que en los ensambles y en las
      cargas multi-modelo coincide con el de entrenamiento. Allí la
      cifra verifica que el ajuste alcanzado sea el mismo bajo cada
      estrategia, no la generalización (\S\ref{sec:exp:quality}).
      ```
### ⚠ T12 (C45) no es un trivial seguro

Su resaltado se lleva **tres** cosas de `experiments.tex:151-171`: la
definición de las clases de tamaño en el epígrafe de la tabla, el bloque
"Criterio de selección", y **el párrafo que establece que $K$ queda aislado por
construcción** (los tres pares E03/E04, E01/E02, E05/E06).

Ese último sostiene afirmaciones que siguen en pie:

- §5.10 (`:1709`): *"La que el banco aísla es $K$: **los tres pares de ensambles
  que lo aíslan por construcción** se mueven los tres en el mismo sentido"*.
- La guía nueva de **C91**, que se apoya en las leyes de $K$.

Y las clases de tamaño, definidas sólo en ese epígrafe, las usan **§5.4 y
§5.6**. **Se aplica parcial**, según lo decidido abajo.

- [x] **C44** · p49 · > "Para estos dos, el paréntesis indica las épocas
      asignadas a cada modelo." · 💬 por qué lo ponemos solo allí y no en
      todos?

      **Por qué estaba sólo ahí:** la tabla **no tiene columna de épocas**. En
      E01--E15 los $K$ *jobs* comparten presupuesto, así que sería un número
      repetido; en E16/E17 cada modelo lleva el suyo.

      **Cambio:** eliminar la asimetría en vez de explicarla ---agregar columna
      **Épocas** para todos y borrar la oración del epígrafe---. Vale más ahora
      que antes, porque la duración pasó a ser la variable que decide compilar
      (C29, C83, H07).

      Épocas del banco (`helpers/experiments.py`, verificadas):

      | E01 | E02 | E03 | E04 | E05 | E06 | E07 | E08 | E09 | E10 | E11 | E12 | E13 | E14 | E15 |
      | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
      | 10 | 10 | 15 | 15 | 20 | 20 | 5 | 5 | 8 | 8 | 5 | 5 | 5 | 10 | 10 |

      E16: 100 / 100 / 120. E17: 10 / 5 / 10. (Confirma el "E15, 10 épocas por
      configuración" que cita §5.9.)

- [x] **C46** · p50 · > "El tamaño del modelo sí se mide… Un diseño cruzado,
      con la compilación como segundo factor…" · 💬 no me queda clara la
      necesidad de todo esto, y lo leí y tampoco entendí mucho

      **Dónde:** `experiments.tex:160-203` · Cap. 5 · §5.2 Diseño de
      experimentos.

      **Cambio:** conservar lo que otras secciones usan y recortar el resto.

      **Se conserva:**
      - Las clases de tamaño (§5.4 y §5.6 las usan).
      - Los tres pares E03/E04, E01/E02, E05/E06 que aíslan $K$ (§5.10 y C91
        dependen de ellos).
      - Que en 3 de 4 contrastes cambia también el *dataset* (§6 lo retoma como
        trabajo futuro, C107).
      - El factorial $4 \times 2 \times 15$.

      **Se va:**
      - El bloque "Criterio de selección", que repite lo que la tabla muestra.
      - El desglose de los cuatro contrastes con sus cocientes ($2.43\times$ a
        $1.22\times$, $1.07$ contra $1.06$).
      - La nota al pie con las 90/90/162/162 corridas.

      **Al aplicar:** H03 cambia "compilación estática" → "compilación" en
      `:191`, dentro de este mismo bloque.
- [x] **C49** · p52 · > "en búsqueda de hiperparámetros el planificador cambia
      el objeto de la comparación" · 💬 decimos esto pero igual comparamos por
      tiempo… o sea, estamos midiendo igual x quién lo termina antes

      **Dónde:** `experiments.tex:314-318` · Cap. 5 · apertura de §5.3 Tiempo
      de ejecución.

      **La objeción es precisa:** el objeto **sigue siendo el tiempo** ---la
      tabla reporta *speedup* igual en HPO---. Lo que cambia es la **causa** de
      la diferencia: la ventaja de Ray viene de podar configuraciones, no de
      repartir mejor el trabajo. Y el documento ya tiene la maquinaria para
      decirlo, con sus dos filas de Ray (FIFO a igual trabajo, y el mejor
      planificador).

      **Cambio:**

      ```latex
      El tiempo se lee en dos partes. En ensamble y validación cruzada
      las cuatro estrategias reciben el mismo trabajo y la pregunta es
      cuál lo termina antes. En búsqueda de hiperparámetros la
      comparación sigue siendo por tiempo, pero la ventaja de Ray
      puede venir de ejecutar menos y no de ejecutar mejor: por eso
      aparece en dos filas, una a igual trabajo y otra con sus
      planificadores (\S\ref{sec:exp:hpo}).
      ```

      **Relacionado:** C88 (D18) es la otra mitad de esto ---explica las dos
      filas en §5.10 y también está marcado como no entendido---.

## D16 · MPS, el agregado y "ninguna domina" — C51, C52, C53, C54, C57

C51 es un dato a verificar contra los CSV; de qué dé depende cómo se reescriben
los otros cuatro, que son la lectura del mismo agregado.

### C51 + C52 + C53 — **DECIDIDO**

**Dónde:** `paper/src/experiments.tex:337-350` · Cap. 5 · §5.3 Tiempo · el
párrafo que lee la Tabla~\ref{tab:summary_speedup} (el agregado).

**Verificado contra `paper/src/table_summary_speedup.tex`.** Fila sin compilar:

| | Todos | Ens. | CV | HPO |
| --- | --- | --- | --- | --- |
| **MPS** | **1.64** ← mejor | 1.56 | **1.71** ← mejor | 1.69 |
| Ray (FIFO) | 1.52 | 1.50 | 1.55 | 1.49 |
| Ray (mejor plan.) | 1.63 | 1.50 | 1.55 | **1.97** ← mejor |
| Modelo Unificado | 1.40 | **1.64** ← mejor | 1.39 | 1.12 |

**C51 tiene razón: MPS gana validación cruzada con 1.71×**, y la propia tabla
la resalta como mejor de su columna. Ni siquiera hizo falta ir a los CSV ---el
texto se desmiente en la oración siguiente: "el Modelo Unificado lidera los
ensambles, **MPS la validación cruzada** y Ray la búsqueda"---.

El resto del párrafo sí está bien: compilando, el Modelo Unificado pasa a
liderar CV (1.60) y Ray retiene HPO (1.68 contra 1.44).

**Los tres comentarios son el mismo problema.** "MPS no gana ningún tipo de
carga", "no produce un ganador único en ninguna de las dos configuraciones" y
"que el agregado no le sirva a nadie es el resultado" dicen lo mismo tres
veces, y el primero lo dice mal. Arreglando la negrita, los otros dos quedan
como repetición y se van.

- [x] **C51** · p53 · > "MPS no gana ningún tipo de carga por sí sola" · 💬 sí
      lo hace, CV sin compilar
- [x] **C52** · p53 · > "pero no produce un ganador único en ninguna de las dos
      configuraciones" · 💬 no entiendo esta afirmación. Vale la pena
      aclararlo?
- [x] **C53** · p53 · > "Que el agregado no le sirva a nadie es el resultado,
      no un defecto de la medición" · 💬 tampoco entiendo esta afirmación

      **Cambio (los tres):** reemplazar `:337-350` por el párrafo de abajo, y
      **borrar** la oración suelta de C53 ("Que el agregado no le sirva a
      nadie…"). Net −40 palabras.

      ```latex
      La columna de todos los experimentos describe una tendencia
      real: sin compilar, MPS y Ray quedan indistinguibles y el Modelo
      Unificado detrás, y compilando se da vuelta. Lo que no hace es
      servir para elegir: el número más alto de esa columna es el
      $1.64\times$ de MPS, pero \textbf{ninguna estrategia gana los
      tres tipos de carga}. Sin compilar el Modelo Unificado lidera
      los ensambles, MPS la validación cruzada y Ray la búsqueda de
      hiperparámetros; compilar mueve el reparto ---el Modelo
      Unificado pasa a liderar también la validación cruzada y Ray
      retiene la búsqueda--- sin uniformizarlo.
      ```

### H09 · "MPS y Ray quedan indistinguibles" — verificar

**Dónde:** `paper/src/experiments.tex:338` · misma oración de apertura del
párrafo de C51.

Sin compilar, la columna "Todos" da MPS 1.64 contra Ray **1.52** bajo FIFO y
**1.63** bajo su mejor planificador. "Indistinguibles" sólo se sostiene contra
la segunda fila ---pero la convención del capítulo, que fija el pie de la misma
tabla, dice que *"salvo aviso, el texto lee la primera"* (FIFO). Contra FIFO
hay un 8 % de diferencia.

O la frase lee la fila que no corresponde, o no se sostiene.

*H09 resuelto en D18, junto con C88: las dos son la misma cuestión ---qué fila
de Ray se lee--- y se arreglan con la misma convención.*

### C54 — **DECIDIDO**

**Dónde:** `paper/src/experiments.tex:355-360` · Cap. 5 · §5.3 · el párrafo que
cuenta corridas por acumulación, después del agregado.

**La afirmación es cierta**, verificada contra los conteos del propio texto:

| umbral | MPS | Ray | Modelo Unificado |
| --- | --- | --- | --- |
| 0.90× | 28 | 28 | 26 |
| 0.75× | 22 | 23 | 17 |
| **0.50×** | **3** | **3** | **7** |

El orden se da vuelta entre 0.75× y 0.50×. El problema es la palabra
**"curvas"**: no hay ninguna figura, el lector tiene tres pares de conteos y
tiene que imaginarse el gráfico que nunca se dibujó.

- [x] **C54** · p53 · > "Las curvas se cruzan más abajo: por debajo de la mitad
      del tiempo llegan tres corridas de MPS y tres de Ray contra siete del
      Modelo Unificado" · 💬 cómo se deriva esto de lo anterior, no me queda
      claro

      **Cambio:** reemplazar la prosa de conteos por una tabla **inline, sin
      float** ---tres filas no justifican un flotante, y al no flotar no puede
      generar blanco ni irse de página, que es la regla del repo---. El cruce
      pasa a verse de un vistazo en vez de tener que reconstruirlo.

      ```latex
      Contadas por acumulación sobre las treinta corridas y sin
      promediarlas, la respuesta es otra:

      \begin{center}\small
      \begin{tabular}{@{} l rrr @{}}
      \toprule
      \textbf{Umbral} & \textbf{MPS} & \textbf{Ray} & \textbf{Mod. Unif.} \\
      \midrule
      $0.90\times$ & 28 & 28 & 26 \\
      $0.75\times$ & 22 & 23 & 17 \\
      $0.50\times$ &  3 &  3 &  7 \\
      \bottomrule
      \end{tabular}
      \end{center}

      MPS y Ray bajan de los dos primeros umbrales más veces que el
      Modelo Unificado, y en el tercero el orden se invierte. MPS y
      Ray ganan más seguido y el Modelo Unificado gana más fuerte, y
      cuál de las dos cosas conviene depende de si lo que se busca es
      acortar una corrida concreta o acortar la cola de todas.
      ```

      Se va "que es la lectura que un promedio no da", redundante con la
      apertura del párrafo ("Una media, sin embargo, contesta mal una
      pregunta…").
- [x] **C57** · p53 · > "los apartados que siguen bajan a los experimentos que
      explican esos promedios" · 💬 no entendí esta afirmación

      **Dónde:** `experiments.tex:407` · Cap. 5 · §5.3, última oración antes de
      `\subsection{Ensamble y validación cruzada}`. Es una frase de
      señalización: avisa que lo que viene no recorre los quince experimentos
      sino los extremos y los contraejemplos, y que el detalle exhaustivo está
      en las tablas. No hay nada mal dicho; se traba en "bajan a" ---usado como
      "descienden al detalle de"--- y en "el recorrido completo", que no está
      definido.

      **Cambio:** reescribirla directa. Se conserva la señalización.

      ```latex
      Los apartados que siguen miran experimentos concretos ---los
      extremos y los contraejemplos--- en lugar de recorrer los
      quince; el detalle completo está en las tablas.
      ```

## D17 · Los ajustes de escala en K — C55, C63, C64, C67

- [x] **C55** · p53 · > "el coeficiente de determinación es 0,35… Sin E06 el
      exponente cae a 0,22 con un intervalo que incluye el cero" · 💬
      simplificar todo esto… parece que al principio decimos que sin E06 la
      tendencia se cae, pero luego que no necesariamente

      **Dónde:** `experiments.tex:379-390` · Cap. 5 · §5.3.

      **No hay contradicción, hay un orden que la simula.** El párrafo da
      primero la fragilidad del ajuste y después dice que **la afirmación no
      descansa en él** sino en los tres pares que aíslan $K$ por construcción.
      Es el argumento correcto, con el remate enterrado. Y pesa más ahora,
      porque **C91 apoya la guía nueva en las leyes de $K$**.

      **Cambio:** mismo orden, "entonces" explícito, sin el desglose de
      apalancamiento. ~140 → ~85 palabras.

      ```latex
      Estos ajustes explican poco ---el coeficiente de determinación
      es $0{,}35$ para el Modelo Unificado, $0{,}29$ para Ray y
      $0{,}08$ para MPS---, y el del Modelo Unificado depende además
      de E06: es el único experimento en el extremo alto del eje, y sin
      él el exponente cae a $0{,}22$ con un intervalo que incluye el
      cero. Lo que sostiene que el Modelo Unificado escala con $K$ no
      es entonces el exponente sino los tres pares que aíslan la
      variable por construcción (\S\ref{sec:exp:design}): los tres se
      mueven en el mismo sentido, y esa comparación no depende de
      ningún ajuste.
      ```

      **Al aplicar:** T16 (C56) borra la oración final del mismo párrafo ("Su
      figura hermana, la de memoria…").

- [x] **C63** · p69 · > "Es el ajuste mejor determinado de los tres…" · 💬 esto
      lo incluiría en cada una de sus propias secciones, no aquí
- [x] **C64** · p69 · > "Con exponente 0.70, duplicar el ancho del grupo cuesta
      un 62 % más de memoria; con 0.19, un 14 %.⁴" · 💬 no entendí esto ni su
      nota al pie

      **Dónde:** `experiments.tex:918-931` · Cap. 5 · §5.5 VRAM.

      **La comparación de C63 se conserva**, en contra de lo que pedía el
      comentario: es justo la frase que justifica que **C91** apoye la guía
      nueva en la ley de memoria. Se reformula como "del capítulo" en vez de
      "de los tres".

      **C64 verificado:** $2^{0.70} = 1.62$ → +62 % ✓ y $2^{0.19} = 1.14$ →
      +14 % ✓. Los números están bien; faltaba mostrar la operación.

      **Cambio:**

      ```latex
      [...] Es el ajuste mejor determinado del capítulo ---explica el
      83 y el 74\,\% de la varianza en MPS y en Ray, contra menos de
      un 40\,\% en los de tiempo y energía--- y el único donde los
      intervalos separan al Modelo Unificado de las otras dos sin
      solaparse.

      [...] La distinción no es de grado sino de tipo. Duplicar el
      ancho del grupo multiplica la memoria por $2^{0.70} = 1.62$ bajo
      MPS y por $2^{0.19} = 1.14$ bajo el Modelo Unificado: un 62\,\%
      más contra un 14\,\%.
      ```

### C67 + H09 — **DECIDIDO** · qué fila de Ray se dibuja

**Hallazgo.** `plot_scatter_util_vs_time` (`plotter.py:2512`) llama a
`_best_scheduler`, cuyo docstring dice *"Keep only each experiment's **fastest**
scheduler"*. O sea, en la Figura 5.16 los puntos de Ray en HPO son **los del
planificador que poda**, no FIFO. Eso justifica la restricción a once ---15 − 4
de HPO--- pero **el epígrafe no lo dice**: sólo "un punto por par (experimento,
estrategia)".

**Y la convención vive en un pasaje que T13 borra.** `"Ray aparece dos veces:
bajo FIFO, la única fila comparable a igual trabajo, y bajo el planificador más
rápido…; salvo aviso, el texto lee la primera"` está en el bloque "Cómo se
presenta cada dimensión de costo", que **T13 (C47)** elimina. Si se aplica tal
cual, quedan sin trazabilidad el "restringido a los once" de C67, la afirmación
de H09, y el propio epígrafe ---al que **T19 (C66)** además le saca la
referencia a la convención de marcadores---.

- [x] **C67** · p71 · > "(R² = 0.01; restringido a los once de ensamble y
      validación cruzada, 0.05)" · 💬 no entendí esto

      **Cambio:** no se toca la figura. El epígrafe declara qué fila de Ray
      dibuja, con lo que la restricción a once pasa a ser explicable y el
      $R^2$ restringido se conserva.

      ```latex
      [al epígrafe de fig:scatter_util]
      [...] Ray aparece con el planificador más rápido de cada
      experimento, que poda, de modo que en búsqueda de
      hiperparámetros no procesa el mismo trabajo que las demás.
      ```

      **Al aplicar:** T19 borra otra parte de ese mismo epígrafe, y C68
      re-renderiza la figura. Las tres se tocan juntas.

- [x] **H09** · `experiments.tex:338` — "MPS y Ray quedan indistinguibles"

      **El dato**, columna "Todos" sin compilar:

      | | FIFO | mejor planificador |
      | --- | --- | --- |
      | MPS | 1.64 | 1.64 |
      | Ray | **1.52** | **1.63** |
      | Modelo Unificado | 1.40 | 1.40 |

      "Indistinguibles" sólo vale leyendo la fila del mejor planificador, contra
      la convención del capítulo. Bajo FIFO, MPS lidera por un 8 %.

      **Cambio:** leer FIFO y describir lo que esa fila dice. **Se aplica
      dentro del párrafo que ya reescribió C51**, cuya apertura conservaba la
      frase original.

      ```latex
      La columna de todos los experimentos describe una tendencia
      real: sin compilar lidera MPS, con Ray detrás y el Modelo
      Unificado tercero, y compilando se da vuelta.
      ```

## D18 · Ray, la poda y los planificadores — C58, C73, C88

*C100 se resolvió con el borrado de la enumeración del Cap. 6 (ver D22).*

- [x] **C58** · p61 · > "Las configuraciones de Ray que ganan son las que
      podan…" · 💬 diría también que los schedulers se podrían agregar a MPS y
      Modelo Unificado, y referenciar que quedó planteado en trabajos futuros

      **Dónde:** `experiments.tex:581` · Cap. 5 · cierre de **§5.3.2 Búsqueda
      de hiperparámetros**.

      **Verificado:** el trabajo futuro (`conclusions.tex:204-227`) menciona
      **sólo al Modelo Unificado**, no a MPS.

      **Y la asimetría es real:** en el Modelo Unificado la máscara de época ya
      provee el mecanismo ---lo dice el propio ítem de trabajo futuro---;
      en MPS haría falta un plano de control que expropie procesos, que es
      justamente lo que Ray aporta. Decirlo evita prometer de más.

      **Cambio:**

      ```latex
      [...] y por eso el análisis de calidad de
      \S\ref{sec:exp:quality} restringe Ray a FIFO. Nada ata la poda
      a Ray: el Modelo Unificado ya tiene el mecanismo en su máscara
      de época, y el Capítulo~\ref{sec:conclusions} lo plantea como la
      extensión de mayor retorno esperable; en MPS exigiría un plano
      de control que expropie procesos, que es justamente lo que Ray
      aporta.
      ```

- [x] **C73** · p78 · > "es un parámetro que esa extensión debería exponer." ·
      💬 presentar el trabajo futuro? no sé si ya lo presentamos antes

      **Dónde:** `experiments.tex:1305-1309` · Cap. 5 · cierre de
      **"El costo de podar"** (`:1259`), dentro de §5.7.

      **Sí, ya está presentado ---después---.** La oración está duplicada casi
      textual en el trabajo futuro (`conclusions.tex:225-227`):

      > §5.7 ---"el umbral de $K$ a partir del cual la poda deja de ser
      > gratuita […] es **un parámetro que esa extensión debería exponer**"
      >
      > Cap. 6 ---"el umbral a partir del cual descartar es seguro **debe ser
      > un parámetro de la extensión** y no una constante del planificador"

      **Cambio:** §5 reporta lo medido; el Capítulo 6 lleva el trabajo futuro.
      Aplica [[limitacion-no-es-trabajo-futuro]].

      ```latex
      La conclusión que se sostiene es que la poda es la palanca más
      efectiva en HPO, pero que su ventaja en tiempo puede comprarse
      con calidad cuando el espacio de búsqueda es chico. Estos cuatro
      experimentos acotan el umbral de $K$ a partir del cual deja de
      ser gratuita, pero no lo determinan.
      ```

- [x] **C88** · p87 · > "Una fila dice qué hace Ray usado como se lo usaría en
      serio y la otra qué hace Ray a igual trabajo" · 💬 no entendí

      **Dónde:** `experiments.tex:1764` · Cap. 5 · §5.10 Síntesis.

      **Cambio:** misma fórmula que usó C49 en la apertura de §5.3, para que
      las dos partes del documento expliquen las dos filas igual.

      ```latex
      Ray aparece en dos filas porque su ventaja en búsqueda puede
      venir de ejecutar menos: una lo mide a igual trabajo, bajo
      FIFO, y la otra con sus planificadores. Son dos preguntas
      distintas y no dos respuestas a la misma.
      ```

## D19 · Energía: ¿ahorro de tiempo o de potencia? — C59

- [x] **C59** · p62 · > "Que los dos exponentes del Modelo Unificado coincidan…
      su ahorro de energía es su ahorro de tiempo, no un ahorro de potencia" ·
      💬 no me queda claro esto… el modelo unificado es mejor energéticamente
      pero no necesariamente ahorra tiempo frente a las demás. Y por qué MPS y
      Ray quedan constantes?

      **Dónde:** `experiments.tex:625-635` · Cap. 5 · §5.4 Eficiencia
      energética, cierre.

      **Las dos dudas son cosas distintas:**

      1. *"No necesariamente ahorra tiempo frente a las demás"* ---cierto, pero
         la afirmación **no compara estrategias**. Los dos exponentes son del
         Modelo Unificado contra su propio *baseline*, sobre el mismo eje $K$:
         eficiencia $K^{0.52}$ y tiempo $K^{0.54}$. Como energía = potencia ×
         tiempo, que coincidan implica potencia $\approx K^{0.02}$, o sea
         plana. Eso es "no es un ahorro de potencia".
      2. *"¿Por qué MPS y Ray quedan constantes?"* ---sus exponentes son 0.05 y
         0.08 con intervalos que contienen el cero: su eficiencia **no mejora
         al crecer el grupo**. El motivo no está dicho: no comparten nada que
         escale con $K$, así que sumar trabajos suma energía en proporción y el
         cociente queda plano.

      **Cambio:** decir las dos cosas. ~+25 palabras, y desaparecen las dos
      preguntas.

      ```latex
      [...] el Modelo Unificado convierte $K$ en eficiencia a
      $K^{0.52}$ ---intervalo al 95\,\% $[0{,}25;\ 0{,}79]$---, dos
      centésimas del $K^{0.54}$ con que lo convierte en tiempo
      (\S\ref{sec:exp:results}). Que los dos exponentes coincidan dice,
      para esa estrategia, que lo que ahorra en energía lo ahorra
      terminando antes y no consumiendo menos potencia. MPS y Ray se
      quedan en $K^{0.05}$ y $K^{0.08}$, con intervalos que contienen
      el cero: su eficiencia no mejora al crecer el grupo, porque no
      comparten nada que escale con $K$ ---cada trabajo conserva su
      proceso, su contexto y su \emph{loader}---.
      ```

      **Al aplicar:** T17 (C60) pone en negrita un pasaje de esta misma
      sección, y C61 (D24) aligera el análisis de la Figura 5.9, enseguida.

## D20 · compile en cargas heterogéneas — C82, C86

Objeción de fondo: el texto dice que en heterogéneas compilar no aporta nada, y
el comentario no lo comparte.

**Verificado contra `paper/src/table_ablation.tex`.** Las filas de `Compile` son
hermanas de `Streams`, las dos colgando de `Vmap`. Leídas contra su padre:

| | Baseline | Vmap | Streams (s/ Vmap) | Compile (s/ Vmap) | $U$ base |
| --- | --- | --- | --- | --- | --- |
| **E16** | 3263 s | 3298 s | 3367 s → 0.98× | 3464 s → **0.95×** | 30.1 % |
| **E17** | 3106 s | 3077 s | 2116 s → **1.45×** | 3084 s → **1.00×** | 87.6 % |

**La objeción es correcta y además el dato no respalda a ninguna de las dos
explicaciones.** Los puntos de equilibrio de §5.8 son 268 s (unificado), 1008 s
(secuencial) y 1322/1325 s (MPS/Ray); E16 y E17 corren 3263 s y 3106 s, o sea
**son las dos corridas más largas de la ablación**, entre 2,3× y 12× por encima
de cualquier equilibrio. Por la ley de duración que C29 acaba de fijar,
compilar tendría que rendir ahí. No rinde.

*(Salvedad de procedencia: los equilibrios se ajustaron sobre T4 con E01–E15 y
E16/E17 corren en L4. La comparación cruza hardware, aunque con esa brecha el
punto se sostiene.)*

**Hipótesis evaluadas y descartadas:**

- *Buckets unitarios* (lo que dice el texto): contradice a §5.8 y la tabla no
  lo sostiene.
- *Duración*: son las corridas más largas. No aplica.
- *Saturación del dispositivo*: cubre E17 (87,6 % de utilización sin ninguna
  extensión, no queda *overhead* de lanzamiento que sacar) pero no E16, que
  está en 30,1 %.
- *Estructura de los modelos / cortes de grafo*: **verificado leyendo
  `helpers/models.py`**. En E16 son `LeNet` (`nn.Sequential` puro con un
  `x.view(x.size(0), -1)`) y ResNet-18/50 de torchvision: sin control de flujo
  sobre valores, sin `.item()`, sin formas dinámicas. Son el caso de manual de
  lo capturable. En E17, `TransformerLM` (`:145`) es `nn.TransformerEncoder`
  con la máscara causal en buffer registrado y `_CBAM` (`:243`) son *pools*
  adaptativos, `sigmoid`, `cat` y `max(dim=1).values`; los dos limpios. El
  único no verificable por lectura es XLM-RoBERTa, cuya implementación es de
  `transformers`. **La hipótesis cubre como mucho uno de los seis modelos.**

**Por qué no se verifica empíricamente:** un `torch._dynamo.explain()` en CPU
contaría cortes de grafo reales en los cinco modelos del repo, pero no diría si
los CUDA Graphs llegaron a engancharse ---eso pide CUDA--- ni de dónde sale el
5 % que cuesta E16. Confirmaría la lectura y dejaría las dos preguntas
abiertas. Además `training.py:303` sólo imprime `[compile] ok`, que significa
que `torch.compile` no tiró excepción: el banco no registra nada más.

**Conclusión: el texto deja de explicar.**

- [x] **C82** · p81 · > "En cargas heterogéneas la compilación no aporta nada…
      XLM-RoBERTa provoca recompilaciones durante el warm-up" · 💬 quitar esto

      **Dónde:** `experiments.tex:1452-1455` · Cap. 5 · §5.8.

      **Cambio:** borrar las dos oraciones. Además de lo pedido, el pasaje
      metía E16/E17 ---que son L4 y viven en la ablación--- en una sección que
      analiza E01–E15 sobre T4. Se lleva también **H05**, la afirmación falsa
      sobre XLM-RoBERTa. −55 palabras.

- [x] **C86** · p86 · > "En E16 y E17 no aporta nada: la heterogeneidad de los
      modelos impide optimizar un grafo conjunto" · 💬 pesado de leer. Además
      la parte final sobre buckets heterogéneos no coincido, el compile debería
      permitir mejorar tiempos si el entrenamiento del bucket, por más que sea
      singular, es lo suficientemente largo, y el modelo permite capturar el
      grafo

      **Dónde:** `experiments.tex:1687-1700` · Cap. 5 · §5.9 Ablación · bloque
      **`torch.compile`**, cuarto de cinco ---los otros: "Qué experimentos
      entran" (`:1491`), "Pérdida fusionada" (`:1604`), "Vmap" (`:1633`),
      "*Streams*" (`:1645`)---.

      **Cambio:** reescribir el bloque. Aligera los números y cambia el cierre
      por la declaración de que el criterio no cubre esos dos casos.

      ```latex
      \textbf{\texttt{torch.compile}.} Es la extensión más rentable de
      las cuatro y también la más desigual. En E15 alcanza
      $2.25\times$ sobre el \emph{Baseline}, contra el $1.08\times$ de
      la rama de \emph{streams}, y sobre la vectorización aporta un
      $2{,}08\times$ ahí y un 16\,\% en E12; en E01 no aporta nada y en
      E06 \emph{cuesta} un 11\,\%, por debajo de lo que la
      vectorización ya daba sola. El reparto sigue al punto de
      equilibrio de \S\ref{sec:exp:compile}: rinde donde la corrida es
      larga. En E16 y E17 no aporta nada sobre la vectorización, y el
      criterio no lo explica: son las dos corridas más largas de la
      ablación.
      ```

## D21 · La recomendación final — C83, C87, C89, C91, C92

**El bloque más pesado.** Si cambia el criterio, cambian §5.8, §5.10, el
Capítulo 6 y el resumen. Conviene resolverlo temprano: D04 depende de él.

### C83 — **DECIDIDO** (esperaba a C91)

**Dónde:** `paper/src/experiments.tex:1461-1479` · Cap. 5 · §5.8 · bloque
**"Qué implica para la guía de selección por tamaño"**, con su nota al pie de
cinco líneas.

**Por qué se pospuso:** el bloque traduce el ajuste de compilación al eje
tamaño, y C91 lo eliminó. Traducirlo a $K$ tampoco sirve: §5.8 mide que $K$ no
predice si compilar conviene ($R^2$ entre 0.00 y 0.06, los cuatro intervalos
cruzando el cero).

**Casi todo lo que aporta ya está dicho justo antes**, en términos de duración
y sin tamaño (`:1437-1441`): *"El caso extremo se da en experimentos cortos…
En E07 compilar cuesta un 187 % en MPS y un 178 % en Ray, contra un 62 % en el
Modelo Unificado… En el otro extremo, en E11 ---ResNet-50, cinco pliegues,
entrenamientos largos--- compilar rinde en las tres."*

Lo único propio del bloque es su última idea.

- [x] **C83** · p81 · > "Qué implica para la guía de selección por tamaño…" ·
      💬 muy pesado de leer también, y con la nota al pie innecesaria que esté
      allí

      **Cambio:** borrar `:1461-1479` entero, incluida la nota al pie, y pegar
      su única idea propia al final del párrafo anterior. ~−140 palabras.

      ```latex
      [al final del párrafo que termina en "…compilar rinde en las
      tres. Los dos son la misma recta leída en sus extremos."]

      Un punto de equilibrio bajo no hace bueno a compilar en régimen
      corto: hace que la ventaja sea mayor cuando el régimen es lo
      bastante largo para que compilar convenga.
      ```
### C87 — **DECIDIDO**

**Dónde:** `paper/src/experiments.tex:1706` · Cap. 5 · apertura de **§5.10
Síntesis de resultados**.

**El error es el del medio: "en las tablas".** Revisadas las diez tablas,
ninguna agrupa por clase de tamaño:

| tabla | agrupa por |
| --- | --- |
| `summary_speedup`, `summary_energy`, `summary_vram`, `summary_util` | estrategia × compilado × **tipo de carga** |
| `integral` | estrategia × compilado |
| `base_ensemble`, `base_cv`, `hpo` | por experimento; `Tam.` es columna descriptiva junto a Modelo, Dataset y $K$ |
| `ablation` | heterogéneos / homogéneos estructurales / homogéneos puros |
| `pruning_cost` | experimento × planificador |

**Pero el tamaño sí es un eje de análisis del capítulo**, y de los fuertes ---en
los cuatro lugares hay conclusión, no decoración---:

| líneas | sección | qué concluye |
| --- | --- | --- |
| 753, 766-770 | **§5.4 Energía** | "en los grandes… en los medianos… y solo en los pequeños se separa: 1.46× en Ray, 1.25× en MPS" |
| 1026 | **§5.6 Utilización** | "en los pequeños hay margen de sobra, y en los grandes MPS y Ray se apelmazan contra el 91--99 %" |
| 1463-1469 | **§5.8 Compilación** | "En los pequeños compilar no conviene en ninguna estrategia… En los grandes rinde en las cuatro" (es **C83**) |
| 1929, 1938, 1945 | **§5.11 Guía** | los tres bloques estructuran la guía entera (es **C91**) |

Menciones descriptivas sueltas en `:478` y `:1503`.

**En figuras**, verificado abriendo los PNG:

- `tradeoff_power_time.png` (**Figura 5.9**): tres paneles, "Modelos pequeños
  (n=6) / medianos (n=5) / grandes (n=4)". Faceteada por clase.
- `scatter_util_vs_time.png` (**Figura 5.16**): **un solo panel, n=15**. Sin
  facetear, aunque el código de fugue sí sabe hacerlo (ver C68).

**Aviso para C91:** su premisa ---"ningún análisis anterior se hizo sobre el
size"--- **no se sostiene**: hay cuatro. Lo que sí es cierto es la otra mitad,
que §5.8 dice que el tamaño no es lo que decide ($\rho$ de Spearman de 0.50
contra la duración).

**Nota de estructura:** la oración anuncia tres maneras y "distinto nivel de
evidencia", pero el párrafo siguiente sólo desarrolla $K$.

- [x] **C87** · p86 · > "El capítulo agrupó los resultados de tres maneras —por
      tipo de carga en las figuras, por clase de tamaño en las tablas y por K
      en los ajustes de escala—" · 💬 revisar, no quedó así

      **Cambio:** se conservan las tres maneras y se corrige **dónde** ocurre
      cada una. El tamaño no agrupa tablas: agrupa la lectura de cada dimensión
      de costo.

      ```latex
      El capítulo agrupó los resultados de tres maneras ---por tipo de
      carga en las figuras y en las tablas de resumen, por clase de
      tamaño en la lectura de cada dimensión de costo, y por $K$ en
      los ajustes de escala--- y las tres no están al mismo nivel de
      evidencia.
      ```

### C91 — **DECIDIDO: el eje pasa a ser el recurso que limita, y $K$**

**Dónde:** `paper/src/experiments.tex:1910-1974` · Cap. 5 · **§5.11 Guía de
selección por régimen**, entera.

**La premisa del comentario es parcialmente falsa, pero la conclusión se
sostiene por otro camino.** No es cierto que "ningún análisis anterior se hizo
sobre el size": hay cuatro (§5.4, §5.6, §5.8 y la propia §5.11 ---ver C87---).
Lo que sí decide es que **el capítulo desautoriza al tamaño como criterio, dos
veces y dentro de la propia guía**:

> `:1946` ---"**El umbral no es el tamaño del modelo** sino el trabajo por
> sub-modelo multiplicado por cuántos hay"
>
> `:1965` ---"ninguna depende del **tamaño del modelo por sí solo**, sino de
> cuánto trabajo hay para repartir entre los sub-modelos de un grupo y de
> cuánto de ese trabajo puede compartirse"

Y §5.8 agrega que el tamaño tampoco predice la duración ($\rho$ de Spearman de
0.50; los pequeños van de 28 s a 1819 s).

**El terreno de la alternativa es más firme que el actual.** Ley de memoria
(§5.5, `:912-929`):

| estrategia | crece como | IC 95 % | VRAM vs. *baseline*, sin compilar |
| --- | --- | --- | --- |
| MPS | $K^{0.70}$ | [0.58, 0.82] | 1.99× |
| Ray | $K^{0.57}$ | [0.44, 0.71] | 2.27× |
| **Modelo Unificado** | **$K^{0.19}$** | [−0.05, 0.43] ← contiene el cero | **1.11×** |

Y el texto dice de ese ajuste: *"es el **ajuste mejor determinado de los tres**
---explica el 83 y el 74 % de la varianza en MPS y en Ray, contra **menos de un
40 %** en las de tiempo y energía--- y **la única donde los intervalos separan
al Modelo Unificado de las otras dos sin solaparse**"*.

O sea: la guía se estructura hoy por una variable que el capítulo desautoriza,
mientras que el resultado mejor determinado de toda la evaluación no organiza
nada. Además un eje por recursos conecta con el estimador de concurrencia
(§4.6), que es precisamente "cuántos *jobs* entran en lo que hay".

- [x] **C91** · p90 · > "Guía de selección por régimen" · 💬 esto quizás lo
      plantearía de otra manera, no por tamaño del modelo. Ningún análisis
      anterior se hizo sobre el size… Quizás por recursos: modelo unificado
      gasta menos memoria, menos energía, y escala bien con K, por lo que si el
      recurso es limitado, MPS y Ray van a tender a no poder entrenar todo
      concurrentemente, modelo unificado sí, tiene más holgura

      **Cambio:** reconstruir §5.11 sobre **qué recurso se agota primero y
      cuántos *jobs* hay**. Cuatro bloques nuevos:

      1. **Cuando la memoria es el límite** → Modelo Unificado. $K^{0.19}$
         contra $K^{0.70}$ y $K^{0.57}$; 1.11× de VRAM contra 1.99× y 2.27×.
         Es el que deja correr el grupo entero de una vez en lugar de partirlo
         en tandas.
      2. **Con holgura y grupo grande ($K \geq 8$)** → Modelo Unificado.
         Escala $K^{0.54}$ en tiempo contra $K^{0.12}$ y $K^{0.25}$.
      3. **Con grupo chico ($K \leq 3$)** → MPS. El Modelo Unificado necesita
         $K$ para repartir el costo de la vectorización; con $K=2$ pierde
         contra el *baseline*.
      4. **HPO** → Ray, por los planificadores y no por su mecanismo de
         concurrencia.

      El tamaño **desaparece como eje**. La compilación entra donde ya entra:
      por el punto de equilibrio de cada estrategia.

      **Falta redactar los cuatro bloques.** Se hace después de cerrar C83, C89
      y H07, que son los que fijan qué se puede afirmar sobre compilar.

**Arrastre de C91:**

- **C83** (`:1461`, "Qué implica para la guía de selección **por tamaño**") se
  reescribe o se cae: traducía el ajuste de compilación a un eje que ya no
  existe. **Por eso C83 se pospuso hasta acá.**
- **C89** y **C92** dan la misma recomendación en §5.10 y en el Capítulo 6.
- El cierre de §5.11 (`:1965-1974`) pasa de moraleja a criterio de entrada, así
  que se reubica.
- **C63** (D17) gana peso: si la guía se apoya en la ley de memoria, la oración
  que dice que es el ajuste mejor determinado deja de ser un comentario al paso.

### C89 — **DECIDIDO**

**Dónde:** `paper/src/experiments.tex:1776-1778` · Cap. 5 · §5.10 Síntesis.

**Las dos premisas del comentario se separan.** Energía y VRAM son cocientes
sobre el *baseline*: **menor es mejor**.

| "Todos" | Spd sin→con | Energía sin→con | VRAM sin→con |
| --- | --- | --- | --- |
| MPS | 1.56 → 1.24 | 0.64 → 0.79 **peor** | 1.92 → 1.96 **peor** |
| Ray (FIFO) | 1.42 → 1.26 | 0.76 → 0.82 **peor** | 2.16 → 2.18 **peor** |
| **Modelo Unificado** | 1.23 → **1.44** | 0.83 → **0.71** mejor | 1.06 → 1.49 **peor** |

- *"La compilación paga igual en cierto punto para todos (en speedup)"* ---
  **cierto**. §5.8: pendiente común a las cuatro, $F(3,52) = 1.60$, $p = 0.20$.
  Lo que cambia es el punto de equilibrio, no la tasa.
- *"Eventualmente también en VRAM y energía"* --- **no en este banco**. En
  energía compilar **empeora** a MPS y a Ray y sólo mejora al Modelo Unificado;
  en VRAM **empeora a las tres**, incluido el Unificado (1.06 → 1.49). Y no hay
  señal de que se dé vuelta con más duración: la ley de §5.8 es sobre tiempo,
  no sobre memoria.

**La afirmación del texto, como lectura de la tabla, es correcta:** compilando,
el Modelo Unificado gana las tres columnas (1.44 / 0.71 / 1.49 contra 1.24 /
0.79 / 1.96 de MPS). Lo que falla es el **encuadre** ---dos mundos disjuntos---
y que **H07** dice que esa ventaja compilada incluye una captura que las otras
tres nunca tuvieron.

- [x] **C89** · p87 · > "la elección de estrategia no es separable de la
      decisión de compilar: sin compilación la síntesis recomienda MPS, y con
      compilación recomienda el Modelo Unificado" · 💬 no me convence esto,
      porque la compilación paga igual en cierto punto para todos (en speedup),
      por lo que eventualmente también en VRAM y energía. Para dar las
      recomendaciones me basaría en las leyes de K

      **Cambio:** alinear con el criterio que fijó C91 ---el orden lo decide
      cuánto hay para repartir, y compilar entra por el punto de equilibrio y
      no como eje aparte---.

      ```latex
      La consecuencia práctica no es que haya dos recomendaciones
      según se compile, sino que el orden entre estrategias lo fija
      cuánto trabajo hay para repartir: el Modelo Unificado gana las
      tres columnas donde el grupo es numeroso, y MPS donde es chico.
      Compilar entra por el punto de equilibrio de cada estrategia
      (\S\ref{sec:exp:compile}) y no como un eje aparte.
      ```
### C92 — **DECIDIDO**

**Dónde:** `paper/src/conclusions.tex:24-45` · Cap. 6 · bloque **"Qué
estrategia conviene, y por qué la pregunta no tiene una sola respuesta"**, el
primero del capítulo.

Es el espejo de C89 en el Capítulo 6, y arrastra las dos decisiones ya
tomadas:

- Abre con "la elección depende de **tres cosas: el tamaño de los modelos,
  cuántos son y si se compila**". **C91** sacó el tamaño; **C89** sacó "si se
  compila" como eje propio.
- Cierra con "quien fije primero una de las dos cosas está fijando la otra sin
  saberlo", que es la punchline objetada.

**Se salva** la caracterización del Modelo Unificado ---"rinde en proporción a
cuántos haya y a lo liviano que sea cada uno"---: eso no es clase de tamaño
sino **trabajo por sub-modelo**, la misma formulación que la guía usa en
`:1946`.

- [x] **C92** · p93 · > "Qué estrategia conviene, y por qué la pregunta no
      tiene una sola respuesta…" · 💬 ataría esto al comentario anterior.
      Además, hacer comparaciones con o sin compilar no es correcto, no son
      grupos separados, es una variable más a tener en cuenta. Hay casos donde
      el modelo unificado gana el grupo entero compilando. Revisaría esto a lo
      largo del doc

      **Cambio:** rebase completo. Los criterios de apertura pasan a ser
      reparto y recurso; el medio se conserva; el cierre cambia la punchline de
      la compilación por la ley de memoria.

      ```latex
      [...] ninguna estrategia domina, y la elección depende de
      cuánto trabajo hay para repartir entre los sub-modelos del grupo
      y de qué recurso se agota primero. MPS es la opción más robusta
      cuando el grupo es chico ---gana ahí la mediana de tiempo y la
      de energía, y es la que menos varía---, Ray gana los cuatro
      experimentos de búsqueda de hiperparámetros por una razón ajena
      a la concurrencia [...igual...], y el Modelo Unificado es el de
      mayor dispersión [...igual...] rinde en proporción a cuántos
      haya y a lo liviano que sea cada uno. Y donde la memoria es lo
      que limita, la elección no admite discusión: su pico crece como
      $K^{0.19}$ contra $K^{0.70}$ y $K^{0.57}$
      (\S\ref{sec:exp:vram}).
      ```

      **Al aplicar:** se caen también "MPS resulta la opción más robusta
      *mientras no se compile*" y "Compilar da vuelta ese orden: el Modelo
      Unificado pasa a ganar tiempo, energía y memoria a la vez", que son las
      dos frases que tratan compilar como eje.

## D22 · Las limitaciones del Capítulo 6 — C85, C93, C95, C104, C106, C107

*C96–C101 resueltos arriba: la enumeración de seis salvedades se borra entera.
C81 se resolvió con C80 (ver D02).*

El encuadre general (C93, C107) es una decisión: cuánto se declara y en qué
tono. Por eso el bloque va junto y ninguno entra en triviales.

### La enumeración de seis salvedades — **DECIDIDA: se borra entera**

**Dónde:** `paper/src/conclusions.tex:128-155` · Cap. 6 · bloque
**"Limitaciones"** (`:103`), que es el último de los cinco del cuerpo del
capítulo ---"Qué estrategia conviene" (`:24`), "Lo que no se ve mirando solo el
tiempo" (`:46`), "Dónde queda el Modelo Unificado" (`:63`), "Contribuciones
alcanzadas" (`:90`), "Limitaciones" (`:103`)--- antes de `\section{Trabajo
futuro}` (`:190`).

**Lo decidió el propio texto.** Su oración de apertura (`:128`) admite la
repetición y la justifica por el agregado:

> "Hay además seis salvedades que **el capítulo anterior declara en el lugar
> donde cada una aparece**, y que **juntas** acotan el alcance de lo que se
> afirma más de lo que lo hace cualquiera por separado."

Cinco de las seis estaban marcadas "quitar, ya se dijo" (C97–C101), y la sexta
(C96) con "no entendí". Si se van cinco, la única razón que el texto da para la
lista ---el efecto agregado--- deja de existir. Se borra la enumeración
completa, con su oración introductoria.

**Verificado antes de borrar:**

- El bloque es autocontenido: termina en `:155`, en
  "…(\S\ref{sec:exp:quality})." Lo que sigue es el bloque de **Cierre**, que
  queda intacto.
- Nada en el resto del documento remite a "las seis salvedades".
- **T21 no se ve afectado:** "cuatro formas" vive en el Cierre (`:157`), no
  acá. Tampoco C103 (`:171`), C104 (`:175`) ni C105 (`:183`).
- El *confound* de compilar queda declarado **una sola vez**, en §5.8, por la
  nueva redacción de C80. Que es donde corresponde.

**Qué sobrevive del bloque "Limitaciones":** sólo `:104-127` ---C93 (tres
repeticiones), C94 (tope de MPS), el párrafo del escenario de laboratorio, y
C95 (búsquedas mayores / Ray)---. Siguen abiertos en D22.

- [x] **C96** · p95 · 💬 no entendí
- [x] **C97** · p95 · 💬 no es relevante en mi opinión, es lo estándar
- [x] **C98** · p95 · 💬 innecesario también, es sabido esto
- [x] **C99** · p95 · 💬 quitar también, ya fue dicho esto en su sección
- [x] **C100** · p95 · 💬 quitar, ya se dijo
- [x] **C101** · p95 · 💬 también ya se dijo

      **Cambio (los seis):** borrar `conclusions.tex:128-155` completo, desde
      "Hay además seis salvedades…" hasta "…(\S\ref{sec:exp:quality})." Son
      ~330 palabras.

- [x] **C85** · p85 · > "queda como línea de estudio." · 💬 referenciar?

      **Dónde:** `experiments.tex:1663` · Cap. 5 · §5.9 Ablación, cierre del
      análisis de por qué los *streams* rinden en E17 y no en E16.

      **Sí, hay dónde:** está casi textual en el ítem de trabajo futuro
      "Separar lo que esta evaluación no separa" (`conclusions.tex:284-288`),
      que C107 conserva.

      **Cambio:** `"y queda como línea de estudio"` → `"y queda planteado en el
      Capítulo~\ref{sec:conclusions}"`.
- [x] **C93** · p95 · > "Tres repeticiones por celda y dos en la ablación
      caracterizan la variabilidad de forma limitada" · 💬 no lo diría tan así,
      parece que no son representativos

      **Dónde:** `conclusions.tex:104-107` · Cap. 6 · primera oración de
      **Limitaciones**.

      **La objeción tiene respaldo numérico, y es más fuerte de lo que
      parecía.** D14/C40 fijó el piso: coeficiente de variación con mediana
      **1,5 % en tiempo**. Con $n = 3$ el error estándar es 0,87 %, y para una
      diferencia entre dos medias ~1,2 %; a dos sigma, ~2,4 %. O sea el banco
      **sí resuelve** diferencias por encima de unos dos o tres puntos. Decir
      que "las diferencias de pocos puntos porcentuales no se distinguen del
      ruido" **subestima el propio banco**.

      **Cambio:** declarar la resolución en vez de descalificar.

      ```latex
      Tres repeticiones por celda y dos en la ablación acotan la
      resolución del banco: con un coeficiente de variación de
      alrededor del 1,5\,\% entre repeticiones
      (\S\ref{sec:exp:setup}), las diferencias por debajo de unos dos
      o tres puntos porcentuales no se separan del ruido.
      ```

- [x] **C95** · p95 · > "en búsquedas mayores el costo de coordinación de Ray
      se amortizaría más favorablemente frente a MPS" · 💬 dependiendo los
      recursos, ni lo diría a esto

      **Dónde:** `conclusions.tex:122-124` · Cap. 6 · Limitaciones.

      **Es especulación no medida.**

      **Cambio:** conservar la limitación ---que los espacios de búsqueda son
      acotados--- y borrar la conjetura.

      ```latex
      [...] y los experimentos de HPO usan espacios de búsqueda
      acotados ($K \leq 9$ configuraciones).
      ```
*C96 a C101 están resueltos arriba: se borra la enumeración entera.*

- [x] **C104** · p96 · > "Ese único criterio explica las tres observaciones
      cruzadas de más arriba" · 💬 no entendí a qué nos referimos

      **Dónde:** `conclusions.tex:175-177` · Cap. 6 · bloque **Cierre**.

      **El referente está a 130 líneas**, en el bloque "Lo que no se ve mirando
      solo el tiempo" (`:46-62`), con tres bloques en el medio ---"Dónde queda
      el Modelo Unificado", "Contribuciones alcanzadas" y "Limitaciones"---.
      Las tres observaciones son: que el orden por energía no coincide con el
      del tiempo, que la utilización no sirve para ordenar estrategias, y que
      compilar no es una mejora uniforme.

      **Cambio:** nombrarlas. ~+25 palabras.

      ```latex
      Ese único criterio explica las tres observaciones cruzadas del
      comienzo del capítulo ---que el orden por energía no sea el del
      tiempo, que la utilización no ordene estrategias, y que compilar
      no rinda igual en todas---, que miradas de a una parecen
      anomalías: son el mismo mecanismo visto desde tres métricas.
      ```

      **Al aplicar:** la tercera observación (`:55-58`) contiene **H08**, la
      afirmación falsa "cada una con su propia caché", que se borra.
- [x] **C106** · p97 · > "quedan descartados por lo que §5.1 explica" · 💬
      revisar si lo explicamos

      **Dónde:** `conclusions.tex:239` · Cap. 6 · trabajo futuro,
      "Caracterización del techo de aprovechamiento".

      **Verificado: sí lo explicamos.** `experiments.tex:93-101` dice que los
      contadores de nivel *profiler* (`ncu`, CUPTI) *"serializan los
      lanzamientos y con ellos el tiempo wall-clock, que es el eje de este
      trabajo"*, y que por eso la cifra sirve para diagnosticar ociosidad y no
      para ordenar estrategias.

      **Cambio:** ninguno. La referencia es correcta.
- [x] **C107** · p98 · > "Separar lo que esta evaluación no separa. Tres
      afirmaciones del Capítulo 5 están medidas pero no atribuidas…" · 💬 no
      estoy convencido si esto es así

      **Dónde:** `conclusions.tex:276-295` · Cap. 6 · cuarto ítem de trabajo
      futuro.

      **Los tres puntos son correctos**, verificados uno por uno:

      1. El confound tamaño/*dataset* ---§5.2 lo declara, y C46 lo conserva---.
      2. Los *streams* en E17 y no en E16 ---§5.9 lo dice, es el pasaje de
         C85---.
      3. La ablación mide las extensiones **sobre** el contexto unificado y no
         el contexto mismo ---su fila *Baseline* es el unificado con todo
         apagado, así que el contexto está presente en las seis
         configuraciones---.

      Y los tres piden corridas nuevas, así que son trabajo real y no
      limitaciones disfrazadas.

      **Lo que sí cambió es la apuesta del primero.** Dice que separar tamaño
      de *dataset* importa porque *"de eso depende que el tamaño ordene a una
      estrategia y no a las otras, que es una de las conclusiones que este
      capítulo sostiene"*. Con **C91**, el capítulo ya no se apoya en el
      tamaño: la guía pasó a recursos y $K$.

      **Cambio:** los tres quedan; el primero deja de apostar a una conclusión
      que ya no está.

      ```latex
      La primera es el efecto del tamaño del modelo: en tres de los
      cuatro contrastes que lo aíslan cambia también el \emph{dataset},
      de modo que repetir la escalera de tamaños sobre uno solo es lo
      que separaría las dos cosas.
      ```

## D23 · El apéndice de equivalencia algebraica — C109

- [x] **C109** · p101 · > "Equivalencia algebraica del Modelo Unificado" · 💬
      revisaría necesidad de este capítulo entero, realmente se nombró 2 veces
      en todo el texto (x lo que recuerdo). Quizás solo mantenemos lo que se
      referencia y listo, no la equivalencia total

      **Dónde:** `paper/src/appendix.tex`, ~4 120 palabras en ocho secciones y
      seis resultados formales.

      | sección | palabras | ¿citada desde el cuerpo? |
      | --- | --- | --- |
      | Alcance de la equivalencia | 435 | — (su propio índice) |
      | Notación | 156 | — |
      | **Separabilidad del gradiente** | 804 | ✓ `method.tex:679` (`lem:apx:sep`) y `:967` (`lem:apx:pointwise`) |
      | Suma frente a promedio | 601 | ✗ |
      | Alineación predicciones--etiquetas | 290 | ✗ |
      | Qué exige congelar un sub-modelo | 602 | ✗ |
      | Correspondencia con la implementación | 524 | ✗ |
      | Lo que la fusión no preserva | 710 | ✗ |

      **La premisa queda a mitad de camino:** el apéndice entero se referencia
      **4 veces** (`method.tex:683` y `:966`, `experiments.tex:1137`,
      `related.tex:173`, más el anuncio de `struture.tex:30`), pero **sólo dos
      de sus seis resultados se citan por nombre**. Los otros cuatro sólo se
      alcanzan por el puntero general, y de ahí la impresión de que el apéndice
      no se usa.

      **Reparo a "quedarse con lo referenciado":** el apéndice demuestra que
      entrenar fusionado **equivale** a entrenar por separado, y eso es todo o
      nada. Sin "suma vs. promedio", "alineación de índices" y "congelar",
      queda una equivalencia parcial ---y `related.tex:173`, que C08 decidió
      conservar, promete lo contrario: *"establece las condiciones que faltan
      […] y qué estado del forward puede romperla"*.

      **Cambio:** el apéndice se conserva entero. Lo que se arregla es que
      cuatro de sus seis resultados no se citan nunca: se agregan los punteros
      por nombre desde donde el cuerpo los necesita.

      | resultado | dónde citarlo |
      | --- | --- |
      | `prop:apx:sumavg` | §4.5, bloque *Fused loss* (la suma de las $K$ pérdidas) |
      | `prop:apx:idx` | §4.5, bloque *vmap* (salidas apiladas) |
      | `prop:apx:freeze` | §4.5, bloque de la máscara de época |
      | `prop:apx:drop` | §4.7, donde se discute el último *minibatch* |

      Cuesta cuatro `\ref`. El apéndice queda igual de largo, pero cada
      resultado tiene un lugar en el cuerpo que lo pide.

      **Al aplicar:** el puntero a `prop:apx:drop` va justo en el pasaje que
      **T08 (C37)** borra. Se deciden juntos.

## D24 · Pasajes pesados del Capítulo 5 — C61, C65, C69, C70, C71, C72, C74, C75, C76, C78, C79, C84 — **CRITERIO FIJADO**

**1 964 palabras** en total, concentradas: §5.8 tiene 799 (C74, C75, C76, C78,
C79) y §5.7 otras 572 (C69–C72).

### El criterio

1. La oración de apertura dice **qué queda establecido**.
2. Sobreviven las cifras que el lector **no puede sacar** de la tabla o figura
   de al lado.
3. El aparato ---$R^2$, $F$, $p$, intervalos--- queda **sólo cuando es el
   argumento**, no cuando lo acompaña.
4. **Nada que otra sección ya diga se repite.**

Objetivo global: **1 964 → ~1 035 palabras** (−47 %).

### Disposición por pasaje

- [x] **C61** · `:745-760` · §5.4, lectura de la Figura 5.9 · 194 → ~110
      **Establece:** concurrir no sube la potencia; el ahorro de energía es el
      de haber terminado antes.
      **Se va:** las medianas 1.03/1.02/1.00×, las 28 de 45 combinaciones, los
      64 W sobre 70 y el tope de 67, y la explicación de por qué $r = 0.89$ no
      demuestra.
      **Queda:** que la potencia relativa se apila en $1\times$, que en los
      modelos grandes las cuatro convergen cerca del límite del dispositivo, y
      la conclusión.
      *(Pedías "quizás una tabla": la Figura 5.9 ya lo es, con sus tres
      paneles por clase de tamaño.)*

- [x] **C65** · `:971-988` · §5.6 · 213 → ~110
      **Establece:** el orden por utilización no es el del tiempo.
      **Se va:** los nueve porcentajes (78/84/82, 62/68/66, 54/52/46) y la
      aclaración de que la Tabla 5.8 usa mediana y en MPS invierte el orden
      entre ensamble y CV.
      **Queda:** que las tres elevan la ocupación en el mismo orden
      ---Ray, MPS, Modelo Unificado---, que ese orden no es el del tiempo, y
      E11 como caso (Ray ocupa 99.1 % y es el más lento).

- [x] **C69** · `:1113-1129` · §5.7 · 193 → ~100
      **Establece:** las cuatro decisiones de medición de la figura de calidad.
      **Se va:** la justificación larga de por qué FIFO ---C67 ya declara la
      convención en el epígrafe de §5.6, y C49/C88 la explican--- y el detalle
      de qué cambia la compilación en la numérica.
      **Queda:** las cuatro decisiones enunciadas, cada una en una línea.

- [x] **C70** · `:1139-1153` · §5.7 · 181 → ~100
      **Establece:** la banda mide indeterminismo del *runtime* a semilla fija,
      no variabilidad del entrenamiento; y los presupuestos son los del banco,
      no los de convergencia.
      **Se va:** la lista de fuentes de indeterminismo (precisión mixta,
      `cudnn.benchmark`, acumulación atómica) y el 13--25 % de *accuracy* sobre
      CIFAR-100.
      **Queda:** las semillas 42/43/44, qué mide la banda, y la acotación sobre
      convergencia.

- [x] **C71** · `:1189-1193` · §5.7 · 62 → ~55
      **No es peso, es claridad.** 💬 "pero si encontramos 2 más, no me queda
      claro". El punto es que la métrica más sensible ---la pérdida--- no
      revela un patrón que la *accuracy* ocultara: marca cinco celdas contra
      tres, y cuatro de las cinco caen en los mismos dos experimentos.
      **Cambio:** reescribir para que "más dos casos aislados" quede explícito
      como *"no hay patrón nuevo"*, que es lo que la oración quiere decir.

- [x] **C72** · `:1281-1291` · §5.7, "El costo de podar" · 136 → ~80
      **Establece:** podar es gratis en E14 y E15, cuesta en E13, y en E12 se
      sugiere sin establecerse.
      **Se va:** los desvíos (2,6 / 6,0 / 1,5 / 1,1) y los puntos exactos.
      **Queda:** los tres veredictos y que *median stopping* casi no poda, así
      que ni paga el costo ni obtiene la ganancia.
      **Ojo:** C73 ya recorta el cierre de esta misma subsección.

- [x] **C74** + **C78** · `:1333-1346` y `:1385-1394` · §5.8 · 200 → ~60
      **Dicen lo mismo:** el epígrafe de la Figura 5.21 y el párrafo que lo
      sigue explican los dos el cociente y el eje horizontal. Por eso C78
      pregunta "por qué se presenta recién ahora".
      **Cambio:** el epígrafe lo explica una vez; **C78 desaparece**.

- [x] **C75** · `:1348-1370` · §5.8 · 303 → ~130
      **Se va:** los 2.4 puntos de $R^2$, $F(3,52) = 1.60$, las pendientes
      individuales de $-0.14$ a $-0.26$, **los cuatro puntos de equilibrio**
      ---H07 ya los lista en el cierre de la sección--- y la cota de 106 s
      derivada de E07.
      **Queda:**

      ```latex
      La Figura~\ref{fig:compile_effect} lo muestra, con la misma forma que los
      ajustes de escala anteriores: el cociente cae como $T^{-0.20}$, es decir a
      dos tercios cada vez que la corrida se hace diez veces más larga. La
      diferencia con los ajustes en $K$ está en dónde queda el resultado: allá
      cada estrategia tenía su exponente, acá el exponente es común a las
      cuatro. Dejar que cada una tenga su pendiente no mejora el ajuste de forma
      detectable ($p = 0{,}20$), de modo que el banco no muestra que la tasa de
      amortización dependa de la estrategia ---que no es lo mismo que mostrar
      que no depende---. Lo que sí se separa con holgura es el desplazamiento
      vertical de las rectas, que se lee como el punto de equilibrio: la
      duración a partir de la cual compilar deja de salir caro.
      ```

      **⚠ Al aplicar:** la salvedad *"el orden entre ellos es el resultado y no
      los segundos exactos"* se va de acá. Hay que confirmar que sobreviva en
      el párrafo de **H07**, que hoy sólo dice "unos 270".

- [x] **C76** · `:1372-1383` · §5.8 · 167 → ~70
      **Establece:** lo que decide si compilar conviene es la duración, no el
      tamaño del grupo.
      **Se va:** los cuatro exponentes en $K$, los $R^2$ de 0.00 a 0.06 y la
      correlación de 0.06 entre $\log K$ y $\log T$.
      **Queda:** un número de cada lado ---que contra $K$ el ajuste no explica
      nada y contra $T$ explica entre el 56 y el 76 %--- y la conclusión.

- [x] **C79** · `:1406-1415` · §5.8 · 129 → ~70
      **Establece:** compilar replica el grafo una vez por proceso, y eso
      explica a la vez el tiempo y la memoria.
      **Se va:** "los exponentes se mueven en la dirección esperada pero por
      menos que su propio error, así que la figura los agrupa en un solo
      ajuste".
      **Queda:** el mecanismo.

- [x] **C84** · `:1491-1505` · §5.9, apertura de la ablación · 186 → ~150
      **No es peso, es orden.** 💬 "arrancaría con el objetivo a medir". Hoy
      abre por el costo ("la ablación no barre los quince: cada configuración
      multiplica el costo de la barrida").
      **Cambio:** invertir ---qué mide la ablación primero, por qué son seis
      después---. Los seis y su justificación (E16/E17 aíslan *streams*, E01/E06
      los extremos de $K$, E12/E15 el caso desfavorable) se conservan: es lo que
      acota el alcance.

## D25 · Los dos resaltados sin comentario — C68, C77

Marcados pero sin nota. Hay que preguntar qué señalaban.

- [x] **C68** · p71 · > "Saber en qué clase de tamaño cae cada punto agrega
      algo que la nube," ---resaltado sin comentario---

      **Dónde:** `experiments.tex:1024` · Cap. 5 · §5.6 Utilización, leyendo
      `fig:scatter_util` (**Figura 5.16**).

      **Qué tenía de raro, y por qué quedó marcada:** la oración dice que la
      clase de tamaño aporta algo y en la misma frase admite que la figura
      **no lo muestra** ---"son las cifras del *baseline* de más arriba las que
      lo dan"---. Es una figura a la que el texto le pide una variable que no
      codifica, y el análisis por tamaño de `:1026` queda sin soporte visual.

      **Cambio:** re-renderizar `scatter_util_vs_time.png` **con faceteo por
      clase de tamaño**, igual que la Figura 5.9.

      No requiere código de ploteo nuevo: `plot_scatter_util_vs_time`
      (`fugue/figs/plotter.py:2489`) ya lo soporta ---su docstring es "What the
      time cost in occupancy, **by size class**" y describe el faceteo--- y
      usa el mismo helper `faceted_scatter` que la 5.9. El parámetro es
      `facet: bool = True`; el render que está en el documento se hizo sin él.

      Después del re-render, reescribir `:1024` para que lea los paneles en
      lugar de mandar al lector al párrafo anterior.

      **Al aplicar:** copiar el render entero de una vez (no sólo esta figura),
      y verificar antes/después.
- [x] **C77** · p80 · > "en Ray, K−0.10 en el secuencial y K+0.05 en el Modelo
      Unificado, con R² de entre 0.00 y 0.06 y los cuatro intervalos cruzando
      el cero" ---resaltado sin comentario---

      **Dónde:** `experiments.tex:1372-1383` · Cap. 5 · §5.8, el ajuste del
      cociente contra $K$.

      **Cae dentro del pasaje de C76**, que ya está marcado como "muy pesado
      para explicar que con $K$ no hay correlación y con $T$ sí".

      **Cambio:** ninguno propio. Lo resuelve **C76** (D24), cuya disposición
      saca exactamente esos números ---los cuatro exponentes en $K$, los $R^2$
      de 0.00 a 0.06 y la correlación de 0.06--- y deja un número de cada lado
      más la conclusión.

---

## Dependencias entre bloques

```
D21 (recomendación final) ─┬─> D04 (spoilers de la intro)
                           ├─> D20 (compile en heterogéneas)
                           └─> D16 (ninguna domina)

D03 (compilación 1 vs K) ──┬─> D04
                           └─> D02 (compile + streams)

D02 ──> T01, T02 (resuelto: T01 no se aplica, T02 sí)
D05 ──> D22 (la salvedad de MPS depende de qué quede en §4.3)
D07 ──> T21 (misma decisión, redacción ya dictada)
D16 ──> D21 (si MPS gana CV, cambia "ninguna domina")
```

## Orden sugerido

Primero los que verifican un hecho contra la fuente, porque cierran solos y
destraban a los demás: **D06, D03, D02, D16, D20**. Después el bloque grande,
**D21**, que es el que arrastra el Capítulo 6 y la introducción. Después el
resto en orden de documento. **D25** se puede preguntar en cualquier momento.

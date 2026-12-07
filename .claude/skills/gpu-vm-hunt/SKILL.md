---
name: gpu-vm-hunt
description: >
  Levantar una VM con GPU de GCP (T4, L4) cuando su zona no tiene stock, sin
  perder el disco con el estado de la campaña. Usar cuando `gcloud compute
  instances start` o `create` fallan con STOCKOUT, ZONE_RESOURCE_POOL_EXHAUSTED
  o "does not have enough resources", o cuando hay que prender, apagar o mover
  `fugue-t4-final` / `fugue-l4-streams`. También para estimar cuánto cuestan
  las VMs prendidas.
---

# Levantar una VM con GPU sin stock en su zona

Las GPU de GCP se agotan por zona. Una VM detenida no tiene reservada su GPU:
al prenderla puede no haber stock, y no hay aviso previo. Apagar una VM de
campaña es barato (solo se paga el disco) pero tiene ese riesgo.

## Reglas

- Todo `gcloud` va con `--configuration <cfg>` (`t4`, `tesina`). Nunca tocar ni
  activar la configuración `default`: es de otra cuenta.
- En macOS, `gcloud` necesita `export CLOUDSDK_PYTHON=/opt/homebrew/bin/python3.14`
  (con el Python 3.9 del sistema se cae).
- No borrar la VM ni el disco originales hasta que la nueva esté arriba y
  verificada. El snapshot queda como respaldo hasta que se decida borrarlo.
- La zona no cambia la clase de máquina: mismo tipo (`custom-8-30720` o
  `n1-standard-8` para la T4, `g2-standard-8` para la L4) y misma GPU.

## Procedimiento

1. **Reintentar en la zona propia** unos minutos: a veces el stock vuelve.
   ```bash
   gcloud compute instances start <vm> --zone <zona> --configuration <cfg>
   ```
2. **Snapshot del disco** (con la VM detenida, queda consistente; tarda unos
   minutos en pasar a `READY`):
   ```bash
   gcloud compute snapshots create <vm>-snap-<ddmm> --source-disk=<disco> \
     --source-disk-zone=<zona> --configuration <cfg>
   ```
3. **Recorrer zonas en paralelo** con `scripts/hunt.sh`. En cada ronda lanza a
   la vez el arranque de la VM original y un `create` desde el snapshot en cada
   zona que ofrece la GPU (`<nuevo>-<zona>`). Gana la primera que levanta;
   las demás de esa ronda se borran. Imprime `UP <nombre> <zona>`.
   ```bash
   scripts/hunt.sh t4 fugue-t4-final us-east1-b fugue-t4-final-snap-0312 \
     fugue-t4-final-b custom-8-30720 nvidia-tesla-t4 40 30
   ```
   - Un `create` desde snapshot tarda ~90 s en fallar (restaura el disco
     antes de pedir la GPU): en serie, 50 zonas son más de una hora por ronda;
     en paralelo, ~2 min.
   - La cuota `GPUS_ALL_REGIONS` (1 en el proyecto `t4`) no frena los intentos
     en paralelo: los que no consiguen GPU fallan por stock, no por cuota.
   - Un `create` fallido se limpia solo (instancia y disco). Si se corta el
     script a mitad de ronda, las instancias en vuelo quedan `STOPPING` con el
     disco `RESTORING` y desaparecen solas en 1–2 min: esperar a que se vayan
     antes de relanzar, y confirmar con
     `gcloud compute operations list --filter="operationType=insert"` que los
     errores son `ZONE_RESOURCE_POOL_EXHAUSTED`.
   - Correrlo en segundo plano. Para la L4: máquina `g2-standard-8`,
     acelerador `nvidia-l4`, configuración `tesina`.
4. **Verificar la VM nueva** antes de usarla:
   - `nvidia-smi` ve la GPU (los drivers vienen en el disco).
   - `~/fugue` y `~/gate.closed` están, y `git -C ~/fugue log -1` es el commit
     esperado.
   - Los procesos que corrían (por ejemplo una campaña esperando en la
     compuerta) no sobreviven al apagado: relanzarlos a mano.
5. **Limpiar** cuando la nueva esté verificada: detenida la original, borrarla
   (y su disco) solo con el visto bueno del autor; ídem el snapshot.

## Costo aproximado (precio de lista on-demand)

| VM | USD/h prendida | USD/día apagada (disco 100 GB) |
| --- | --- | --- |
| T4 (8 vCPU, 30 GB, us-east1) | ~0,76 | ~0,3 |
| L4 `g2-standard-8` (Seúl) | ~1,0–1,1 | ~0,3 |

El gasto real solo se ve en la consola (*Billing → Reports*): la Billing
Budget API está deshabilitada y no hay export a BigQuery. Las dos VMs facturan
a cuentas distintas.

## Lecciones del bootstrap remoto

- Si el paso 1 (driver) termina con `reboot`, no lanzar el paso 2 con solo ver
  que `nvidia-smi` responde: el driver ya carga antes del reinicio, y el
  reinicio mata lo que se haya lanzado. Esperar a que `/proc/uptime` muestre
  un arranque posterior a la última escritura del log del paso 1.
- `pgrep -f <script>` por `gcloud compute ssh` encuentra su propia línea de
  comando (`bash -c "... <script> ..."`), también con el patrón entre
  corchetes si el nombre aparece literal en otra parte del comando. Anclar:
  `pgrep -f '^/bin/bash /home/<user>/[s]cript.sh'`.

## Antecedentes

- 3-12-2026: `fugue-t4-final` (us-east1-b) no volvió a arrancar tras apagarla
  (STOCKOUT). A las 04:38 UTC no había T4 en ninguna de las 50 zonas. Cuatro
  rondas desde el snapshot (~15 min cada una) no encontraron nada. A las
  05:53, desde imagen, hubo T4 en `europe-west4-c` a la tercera ronda, y L4 en
  `europe-west6-b` a la cuarta.
- Noviembre 2026: `tesina-l4` y `tesina-t4` se crearon con un loop por zonas
  (ver `docs/feedback/13-11-2026/handoff-t4-hpo-unificado.md`).

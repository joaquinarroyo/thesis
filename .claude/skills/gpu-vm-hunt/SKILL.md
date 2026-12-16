---
name: gpu-vm-hunt
description: >
  Levantar y operar las VMs con GPU de GCP (T4, L4) donde corren las campañas
  de fugue: crearlas desde cero (driver NVIDIA, DKMS, fugue y el plugin de la
  tesis), recuperarlas cuando su zona no tiene stock sin perder el disco, y
  traer los resultados a `data/`. Usar cuando `gcloud compute instances start`
  o `create` fallan con STOCKOUT, ZONE_RESOURCE_POOL_EXHAUSTED o "does not
  have enough resources", cuando hay que crear, prender, apagar o mover
  `fugue-t4-final` / `fugue-l4-streams`, cuando falla el driver o DKMS, o para
  estimar costos y cuota.
---

# VMs con GPU para las campañas

Las GPU de GCP se agotan por zona. Una VM detenida no tiene reservada su GPU:
al prenderla puede no haber stock, y no hay aviso previo. Apagar una VM de
campaña es barato (solo se paga el disco) pero tiene ese riesgo.

## Reglas

- Todo `gcloud` va con `--configuration <cfg>` (`t4`, `tesina`). Nunca tocar ni
  activar la configuración `default`: es de otra cuenta.
- En macOS, `gcloud` necesita `export CLOUDSDK_PYTHON=/opt/homebrew/bin/python3.14`.
  Con el Python 3.9 del sistema **falla en silencio**: imprime un warning,
  devuelve salida vacía y código 0, y parece que no hay cuentas ni proyecto.
- No borrar la VM ni el disco originales hasta que la nueva esté arriba y
  verificada. El snapshot queda como respaldo hasta que se decida borrarlo.
- La zona no cambia la clase de máquina: mismo tipo (`custom-8-30720` o
  `n1-standard-8` para la T4, `g2-standard-8` para la L4) y misma GPU.

## Crear una VM desde cero

1. **Presupuesto primero.** Los créditos de prueba vencen a los 90 días, se
   usen o no (en una cuenta anterior vencieron USD 516 sin gastar). Anotar la
   fecha y crear la alerta al abrir la cuenta:
   ```bash
   gcloud billing budgets create --billing-account=<ACCOUNT_ID> \
     --display-name="tesina" --budget-amount=50USD \
     --threshold-rule=percent=0.5 --threshold-rule=percent=0.9
   ```
2. **Cuota.** Por defecto es 1 T4 por región y `GPUS_ALL_REGIONS=1`: una sola
   GPU en toda la cuenta. No se pueden solapar dos instancias con GPU.
3. **Crear barriendo zonas.** El stockout de T4 es la norma (una vez hubo 19
   zonas agotadas antes de que `europe-central2-c` aceptara): el barrido es el
   plan, no el plan B. Para crear desde imagen en paralelo, `scripts/hunt.sh`
   (abajo); en serie:
   ```bash
   for Z in $(gcloud compute accelerator-types list --filter="name=nvidia-tesla-t4" \
                --format="value(zone)" --configuration <cfg> | sort); do
     OUT=$(gcloud compute instances create "$NAME" --zone="$Z" --configuration <cfg> \
         --machine-type=n1-standard-8 --accelerator=type=nvidia-tesla-t4,count=1 \
         --maintenance-policy=TERMINATE \
         --image-family=ubuntu-2204-lts --image-project=ubuntu-os-cloud \
         --boot-disk-size=100GB --boot-disk-type=pd-balanced 2>&1) \
       && { echo "creada en $Z"; break; }
     echo "$Z agotada"
   done
   ```
   No canalizar el `create` a `tail`: el código de salida de un pipeline es el
   del último comando, y el barrido «encuentra» stock en la primera zona que
   falló.
   - La plataforma de CPU la asigna GCP y queda en los datos (`cpu_model`).
     Para filas comparables con las viejas, `--min-cpu-platform "Intel
     Skylake"` (más stockout) o medir que la diferencia no mueve los tiempos.
   - E17 pica ~14 GB de VRAM: necesita L4. E16 entra en T4.
4. **Driver NVIDIA.** Ubuntu 22.04 no trae driver ni el repositorio CUDA, y
   DKMS falla sin gcc-12 (los kernels `-gcp` se compilaron con gcc-12):
   ```bash
   sudo apt-get install -y gcc-12
   wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.1-1_all.deb
   sudo dpkg -i cuda-keyring_1.1-1_all.deb && sudo apt-get update
   sudo apt-get install -y cuda-drivers && sudo reboot
   ```
   Después de un update de kernel, si `nvidia-smi` falla: `dkms status`, y
   `sudo dkms install <módulo>/<versión> -k $(uname -r) && sudo modprobe nvidia`.
5. **fugue y el plugin de la tesis.** Clonar fugue (deploy key de la VM) y
   correr `./setup.sh`: elige el wheel de torch según el driver; verificar que
   torch quedó con el sufijo CUDA esperado (`+cu130`). Los experimentos
   E01–E17 los registra el plugin `fugue_thesis` de este repo, y sus modelos y
   datasets necesitan el extra `fugue`. Clonarlo e instalarlo en el mismo venv,
   en este orden:
   ```bash
   source ~/fugue/venv/bin/activate
   pip install -e "$HOME/thesis[fugue]"    # el plugin y sus dependencias
   pip install --no-deps -e ~/fugue        # devuelve el clon editable de fugue
   pip check
   ```
   El extra fija `fugue-bench` a un commit de git, y pip reemplaza con esa
   versión el fugue editable que dejó `setup.sh`: la tercera línea lo vuelve a
   poner sin tocar nada más. torch queda con el sufijo CUDA (`2.11.0+cu130`
   cumple `==2.11.0`). Al revés (la tesis antes que `setup.sh`), torch vendría
   de PyPI y `setup.sh` ya no lo cambiaría. Después:
   ```bash
   fugue list        # E01–E17 junto a las demos
   fugue validate    # modelo, dataset y perfil de cada experimento
   fugue prefetch    # ninguna descarga dentro de una medición
   ```
   Si los datasets ya están en disco, `FUGUE_DATA_DIR` apunta ahí y
   `FUGUE_OFFLINE=1` prohíbe descargar.
   Para desplegar cambios, si `git pull` choca con algo local, usar
   `git checkout origin/main -- <archivos>`.

## Durante la campaña

- Solo lecturas de log/CSV y `nvidia-smi`. Ningún otro workload en la VM:
  contamina las mediciones.
- No hace falta limpiar el cache de Inductor a mano: fugue lo pone en un
  directorio temporal por proceso (`helpers/runtime_env.py` en fugue) y cada
  celda es un proceso nuevo, así que `--compile` mide siempre en frío.
- `runs/` de fugue no se versiona. Al terminar cada pasada, traer los dos CSV
  a este repo y commitearlos en `data/` (actualizando de qué commit de fugue
  salieron en `data/README.md`):
  ```bash
  gcloud compute scp <vm>:~/fugue/runs/master_groups.csv \
    <vm>:~/fugue/runs/master_individual.csv data/ --zone <zona> --configuration <cfg>
  ```
  La accuracy es una columna: los dos CSV son el resultado completo.
- Nunca encadenar `git add -A` con `git reset --hard` en la VM: el `reset`
  borra del disco lo que el `add` metió sin commitear.

## Recuperar una VM sin stock en su zona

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

Una VM detenida no tiene GPU reservada: apagarla ahorra, pero puede no volver
a arrancar. Presupuestar las campañas de corrido.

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

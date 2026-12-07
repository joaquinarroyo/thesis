#!/bin/bash
# Bring up a GPU VM when its zone is out of stock, keeping its disk.
#
#   hunt.sh <config> <vm> <home-zone> <source> <new-vm> <machine-type> <accel-type> [rounds] [pause-s]
#
# <source> is a snapshot name, or image:<family>/<project> for a clean disk
# (e.g. image:ubuntu-2204-lts/ubuntu-os-cloud). <vm> may be "-": then there is
# no original VM to start, and every zone that offers the GPU is tried.
#
# Each round, in parallel: start <vm> in <home-zone>, and create a VM from
# <source> (same machine type and GPU) in every other zone that offers
# <accel-type>, named <new-vm>-<zone>. The first to come up wins (the original
# VM if it started); every other VM created in the same round is deleted.
# Prints "UP <name> <zone>". A failed create leaves nothing behind. Never
# touches the gcloud "default" configuration.
set -u
CFG=$1 VM=$2 HOME_ZONE=$3 SRC=$4 NEW=$5 MT=$6 ACC=$7 ROUNDS=${8:-20} PAUSE=${9:-30}
G="gcloud --configuration $CFG --quiet"
case "$SRC" in
  image:*) I=${SRC#image:}; DISK=(--image-family "${I%/*}" --image-project "${I#*/}") ;;
  *) DISK=(--source-snapshot "$SRC") ;;
esac
[ "$VM" = - ] && HOME_ZONE=none
ZONES=$($G compute accelerator-types list --filter="name=$ACC" --format="value(zone)" 2>/dev/null \
  | grep -v "^$HOME_ZONE$" | sort -u)
D=$(mktemp -d)
try_zone() {  # $1 zone -> writes $D/<zone>.ok with the time it came up
  local z=$1 out
  out=$($G compute instances create "$NEW-$z" --zone "$z" --machine-type "$MT" \
    --accelerator "type=$ACC,count=1" --maintenance-policy TERMINATE \
    --provisioning-model STANDARD "${DISK[@]}" \
    --boot-disk-size 100GB --boot-disk-type pd-balanced 2>&1) \
    && { date +%s.%N > "$D/$z.ok"; return; }
  echo "$out" | grep -qiE "STOCKOUT|RESOURCE_POOL_EXHAUSTED|enough resources|not available" \
    || echo "  $z: $(echo "$out" | grep -iE "error|message|quota" | head -1 | cut -c1-150)"
}
for r in $(seq 1 "$ROUNDS"); do
  echo "$(date -u +%T) round $r ($(echo $ZONES | wc -w) zones + $HOME_ZONE)"
  rm -f "$D"/*.ok
  [ "$VM" = - ] || ( $G compute instances start "$VM" --zone "$HOME_ZONE" >/dev/null 2>&1 \
      && date +%s.%N > "$D/HOME.ok" ) &
  for z in $ZONES; do try_zone "$z" & done
  wait
  ups=$(cd "$D" && for f in *.ok; do [ -e "$f" ] && echo "$(cat "$f") ${f%.ok}"; done | sort -n | cut -d' ' -f2)
  if [ -n "$ups" ]; then
    win=$(echo "$ups" | head -1)
    for z in $(echo "$ups" | tail -n +2); do
      if [ "$z" = HOME ]; then $G compute instances stop "$VM" --zone "$HOME_ZONE" >/dev/null 2>&1
      else $G compute instances delete "$NEW-$z" --zone "$z" >/dev/null 2>&1 & fi
      echo "  extra $z released"
    done
    wait
    if [ "$win" = HOME ]; then echo "UP $VM $HOME_ZONE"; else echo "UP $NEW-$win $win"; fi
    exit 0
  fi
  echo "  no stock anywhere"
  sleep "$PAUSE"
done
echo "NO VM after $ROUNDS rounds"; exit 1

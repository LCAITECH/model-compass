#!/usr/bin/env bash
# Update the public site from origin/main, and put the old one back if the
# new one does not answer.
#
#   bash deploy/update.sh            # update only if origin/main moved
#   bash deploy/update.sh --force    # rebuild even if it did not
#
# Run it on the host, from the clone the container is built from. The
# container is down for a few seconds while it restarts, so say so before
# running it. Needs a clean clone: a rollback resets the working tree.

set -euo pipefail

cd "$(dirname "$0")/.."

compose=(docker compose -f deploy/compose.yaml)
image=model-compass
port=8070
if [ -f deploy/.env ]; then
  port=$(sed -n 's/^COMPASS_PORT=//p' deploy/.env | tail -1)
  port=${port:-8070}
fi
base="http://127.0.0.1:${port}"
smoke_path=${MC_SMOKE_PATH:-/}   # overridable so the rollback can be rehearsed

if ! git diff --quiet || ! git diff --cached --quiet; then
  echo "The clone has local changes; refusing to update (a rollback would discard them)." >&2
  exit 1
fi

before=$(git rev-parse HEAD)
git fetch -q origin
target=$(git rev-parse origin/main)

if [ "$target" = "$before" ] && [ "${1:-}" != "--force" ]; then
  echo "Already at ${before:0:7}; nothing to update."
  exit 0
fi

healthy() {
  # The home page answers 200 and a real recommendation renders.
  local body
  [ "$(curl -s -o /dev/null -w '%{http_code}' "${base}${smoke_path}")" = 200 ] || return 1
  body=$(curl -s -X POST "${base}/recommend" \
    -d 'use_case=bot&language=es&budget=low&priority_1=cost') || return 1
  grep -q 'Recommended model' <<<"$body"
}

wait_healthy() {
  for _ in $(seq 1 30); do
    if healthy; then return 0; fi
    sleep 2
  done
  return 1
}

echo "Updating ${before:0:7} -> ${target:0:7}"
git merge --ff-only -q "$target"

# Keep what is running as the rollback image before the build replaces it.
docker tag "${image}:latest" "${image}:previous" 2>/dev/null || true

"${compose[@]}" up -d --build

if wait_healthy; then
  echo "Updated and answering: ${base} at $(git rev-parse --short HEAD)."
  exit 0
fi

echo "The new version did not answer within 60 s; rolling back." >&2
git reset -q --hard "$before"
if docker image inspect "${image}:previous" >/dev/null 2>&1; then
  docker tag "${image}:previous" "${image}:latest"
  "${compose[@]}" up -d --no-build --force-recreate
else
  echo "No previous image to restore; rebuilding the old commit." >&2
  "${compose[@]}" up -d --build
fi

# The rehearsal path is deliberately wrong, so check the rolled-back site
# on the real home page.
smoke_path=/
if wait_healthy; then
  echo "Rolled back to ${before:0:7} and answering." >&2
else
  echo "Rolled back to ${before:0:7} but it does not answer either. Look at: docker logs model-compass" >&2
fi
exit 1

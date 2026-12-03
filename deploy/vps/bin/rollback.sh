#!/usr/bin/env bash
# Roll 341.calebmayaka.com back to the image from before the last deploy (or a given tag).
#   bin/rollback.sh            -> comp341:previous
#   bin/rollback.sh 4ebf6d2    -> comp341:4ebf6d2   (list: sudo docker images comp341)
# Does NOT undo database migrations; restore a backup if a migration is the problem.
set -euo pipefail
cd /srv/apps/341.calebmayaka.com
TAG=${1:-previous}
sudo docker image inspect "comp341:$TAG" >/dev/null
sudo docker tag "comp341:$TAG" comp341:latest
sudo docker compose up -d --no-build --force-recreate
echo "== rolled back to comp341:$TAG"

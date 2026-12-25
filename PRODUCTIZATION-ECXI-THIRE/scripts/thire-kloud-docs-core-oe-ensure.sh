#!/bin/sh
set -eu
echo "THIRE-KLOUD-DOCS-PENTEST-CORE-OE ensure BEGIN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if command -v docker >/dev/null 2>&1; then
  for c in traefik-traefik-1 \
    authentik-lqhe-redis-1 authentik-lqhe-postgresql-1 \
    authentik-lqhe-authentik-worker-1 authentik-lqhe-authentik-server-1 \
    globexdata-appstack-db-1 globexdata-appstack-wp-1 \
    perplexica-xlet-tinyauth-1 perplexica-xlet-perplexica-1; do
    if docker ps -a --format '{{.Names}}' | grep -qx "$c"; then
      docker start "$c" >/dev/null 2>&1 || true
      st=$(docker inspect -f '{{.State.Running}}' "$c" 2>/dev/null || echo false)
      echo "C $c running=$st"
    else
      echo "ABSENT $c"
    fi
  done
else
  echo "docker absent — run on BIGBRO for runtime stacks"
fi
echo "SUBSTRATES=thire,kloud,docs,_non_collabs2"
echo "PENTEST_TREES=index_only"
echo "THIRE-KLOUD-DOCS-PENTEST-CORE-OE ensure END $(date -u +%Y-%m-%dT%H:%M:%SZ)"

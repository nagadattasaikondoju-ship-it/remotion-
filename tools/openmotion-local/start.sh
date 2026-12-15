#!/usr/bin/env bash
# Self-hosted OpenMotion in this container (no Docker here): PostgreSQL 16 + Redis 7 + s3rver (MIT, disk-backed S3),
# then OpenMotion's own bootstrap (migrate, S3 bucket, template catalog) and its api / media / render processes.
#   bash tools/openmotion-local/start.sh          start everything (idempotent), Studio on http://127.0.0.1:4173
#   bash tools/openmotion-local/start.sh stop     stop everything
# State lives in tools/openmotion-local/data/ (gitignored). Model generation runs in mock mode: nothing paid, nothing uploaded.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); OM=$(cd "$HERE/../skill-repos/nexu-io_openmotion" && pwd); D=$HERE/data; L=$D/logs
PGBIN=/usr/lib/postgresql/16/bin; CHROME=${CHROME:-/opt/pw-browsers/chromium}
mkdir -p "$D/s3" "$D/redis" "$L"; chmod 755 "$HERE" "$D"

if [ "${1:-}" = stop ]; then
  pkill -f "src/entrypoints/(api|worker).ts" || true; pkill -f "s3rver" || true
  redis-cli -p 6379 shutdown nosave 2>/dev/null || true
  su postgres -s /bin/sh -c "$PGBIN/pg_ctl -D $D/pg stop -m fast" 2>/dev/null || true; exit 0
fi

# env for every OpenMotion process (local dev values only; the PAT/secret below never leave this machine)
[ -f "$D/secrets" ] || printf 'SESSION_SECRET=%s\nDEV_PAT=om_pat_devlocal_%s\n' "$(openssl rand -hex 32)" "$(openssl rand -hex 12)" > "$D/secrets"
set -a; . "$D/secrets"
NODE_ENV=development LOG_LEVEL=info PORT=4173 BIND_HOST=127.0.0.1 APP_PUBLIC_ORIGIN=http://127.0.0.1:4173 PREVIEW_PUBLIC_ORIGIN=
DATABASE_URL=postgres://openmotion:openmotion_local@127.0.0.1:5432/openmotion REDIS_URL=redis://127.0.0.1:6379
S3_ENDPOINT=http://127.0.0.1:9000 S3_PUBLIC_ENDPOINT=http://127.0.0.1:9000 S3_REGION=us-east-1 S3_BUCKET=openmotion
S3_ACCESS_KEY_ID=S3RVER S3_SECRET_ACCESS_KEY=S3RVER S3_FORCE_PATH_STYLE=true
AUTH_MODE=dev DEV_WORKSPACE_ID=00000000-0000-4000-8000-000000000001 DEV_USER_ID=00000000-0000-4000-8000-000000000002
MCP_OAUTH_MODE=proxy MODEL_GATEWAY_MODE=mock OPENDESIGN_BILLING_SYNC_ENABLED=false OPENMOTION_TRACKING_ENABLED=0
CATALOG_SYNC_FETCH_REMOTE=false MOTION_BROWSER_PATH=$CHROME HYPERFRAMES_BROWSER_PATH=$CHROME RENDER_CONCURRENCY=1 MEDIA_CONCURRENCY=4
set +a

# PostgreSQL (initdb refuses root, so it runs as the postgres user)
if [ ! -f "$D/pg/PG_VERSION" ]; then mkdir -p "$D/pg"; chown postgres "$D/pg"; su postgres -s /bin/sh -c "$PGBIN/initdb -D $D/pg -U postgres -A trust >/dev/null"; fi
touch "$L/pg.log"; chown postgres "$L/pg.log"
su postgres -s /bin/sh -c "$PGBIN/pg_ctl -D $D/pg status" >/dev/null 2>&1 || su postgres -s /bin/sh -c "$PGBIN/pg_ctl -D $D/pg -l $L/pg.log -w -o '-p 5432 -h 127.0.0.1 -k /tmp' start" >/dev/null
psql -h 127.0.0.1 -U postgres -tAc "select 1 from pg_roles where rolname='openmotion'" | grep -q 1 || psql -h 127.0.0.1 -U postgres -qc "create role openmotion login password 'openmotion_local'"
psql -h 127.0.0.1 -U postgres -tAc "select 1 from pg_database where datname='openmotion'" | grep -q 1 || psql -h 127.0.0.1 -U postgres -qc "create database openmotion owner openmotion"

# Redis (BullMQ needs noeviction) and S3
redis-cli -p 6379 ping >/dev/null 2>&1 || redis-server --port 6379 --bind 127.0.0.1 --dir "$D/redis" --appendonly yes --maxmemory 512mb --maxmemory-policy noeviction --daemonize yes --logfile "$L/redis.log"
pgrep -f s3rver >/dev/null || (nohup node "$HERE/node_modules/s3rver/bin/s3rver.js" -d "$D/s3" -p 9000 -a 127.0.0.1 > "$L/s3.log" 2>&1 &)
for i in $(seq 1 30); do curl -s -o /dev/null http://127.0.0.1:9000 && break; sleep 1; done

cd "$OM"
node --experimental-strip-types scripts/init-s3.ts > "$L/init-s3.log" 2>&1 || { tail -5 "$L/init-s3.log"; exit 1; }
node --experimental-strip-types src/db/migrate.ts > "$L/migrate.log" 2>&1 || { tail -5 "$L/migrate.log"; exit 1; }
[ -f "$D/.catalog-synced" ] || { node --experimental-strip-types scripts/sync-catalog-cas.ts > "$L/catalog.log" 2>&1 && touch "$D/.catalog-synced" || { tail -5 "$L/catalog.log"; exit 1; }; }

start() { [ -f "$D/$1.pid" ] && kill -0 "$(cat "$D/$1.pid")" 2>/dev/null && return
  WORKER_ROLE=$2 nohup node --experimental-strip-types "$3" > "$L/$1.log" 2>&1 & echo $! > "$D/$1.pid"; }
start api api src/entrypoints/api.ts; start media media src/entrypoints/worker.ts; start render render src/entrypoints/worker.ts
for i in $(seq 1 60); do curl -s -o /dev/null http://127.0.0.1:4173 && break; sleep 1; done
curl -s -o /dev/null -w "Studio http://127.0.0.1:4173 -> HTTP %{http_code}\n" http://127.0.0.1:4173
echo "MCP: http://127.0.0.1:4173/mcp  (Authorization: Bearer \$DEV_PAT from $D/secrets)"

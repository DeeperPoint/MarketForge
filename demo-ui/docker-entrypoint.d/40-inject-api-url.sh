#!/bin/sh
# Runs automatically before nginx starts (official nginx image convention: every
# executable *.sh in /docker-entrypoint.d/ runs, in name order). Renders
# index.html.template -> index.html with $COSOLVENT_API_URL substituted, so the
# same image works against any API origin without a rebuild.
set -eu

envsubst '${COSOLVENT_API_URL}' \
  < /usr/share/nginx/html/index.html.template \
  > /usr/share/nginx/html/index.html

echo "[demo-ui] COSOLVENT_API_URL=$COSOLVENT_API_URL baked into index.html"

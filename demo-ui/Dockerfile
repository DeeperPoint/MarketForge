# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
#
# Static-file server for the digital twin demo UI. No build step: this is plain
# HTML/CSS/JS, so the image just needs something to serve it — nginx.
FROM nginx:1.27-alpine

# Overridable at `docker run -e` / compose `environment:` — the API origin the
# browser talks to. Defaults to the twin stack's own Cosolvent API port.
ENV COSOLVENT_API_URL=http://localhost:18000

COPY index.html /usr/share/nginx/html/index.html.template
COPY app.js styles.css /usr/share/nginx/html/
COPY docker-entrypoint.d/40-inject-api-url.sh /docker-entrypoint.d/40-inject-api-url.sh
RUN chmod +x /docker-entrypoint.d/40-inject-api-url.sh

EXPOSE 80

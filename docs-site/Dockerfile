FROM node:26-alpine AS dependencies

ENV PNPM_HOME=/pnpm
ENV PATH="${PNPM_HOME}:${PNPM_HOME}/bin:/workspace/docs-site/node_modules/.bin:${PATH}"
WORKDIR /workspace

COPY docs-site/package.json docs-site/pnpm-lock.yaml docs-site/pnpm-workspace.yaml ./docs-site/
RUN npm install --global "$(node -p 'require("./docs-site/package.json").packageManager')"

RUN --mount=type=cache,id=miniproto-docs-pnpm,target=/pnpm/store pnpm config set store-dir /pnpm/store && pnpm --dir docs-site install --frozen-lockfile

FROM dependencies AS builder

ARG MINIPROTO_DOCS_SITE=http://localhost
ENV MINIPROTO_DOCS_SITE=${MINIPROTO_DOCS_SITE}
ENV MINIPROTO_DOCS_BASE=/
ARG NODE_OPTIONS
ENV NODE_OPTIONS=${NODE_OPTIONS}
ENV ASTRO_TELEMETRY_DISABLED=1

COPY docs/ ./docs/
COPY LICENSE ./
COPY examples/ ./examples/
COPY docs-site/ ./docs-site/
RUN pnpm --dir docs-site build

FROM alpine:3 AS artifact

WORKDIR /site
COPY docs-site/dist/ ./
RUN test -f index.html && test -f start/installation/index.html && test -f tutorial/index.html && test -f examples/checklist_bot.py && test -f pagefind/pagefind.js && test -f index.md && test -f llms-full.txt && test -f og.jpg && test -f blog/rss.xml && test -f benchmarks/index.html && test -f benchmarks/miniproto-benchmarks.zip && test -f reference/navigation.json && ! grep -q 'href="/miniproto/' index.html

FROM nginxinc/nginx-unprivileged:stable-alpine AS runtime-base

LABEL org.opencontainers.image.authors="EDM115 <docker@edm115.dev>"
LABEL org.opencontainers.image.base.name="nginxinc/nginx-unprivileged:stable-alpine"
LABEL org.opencontainers.image.licenses="MIT"
LABEL org.opencontainers.image.source="https://github.com/EDM115/miniproto.git"
LABEL org.opencontainers.image.title="miniproto documentation"
LABEL org.opencontainers.image.url="https://miniproto.edm115.dev"

USER root
RUN sed -i '1iload_module /usr/lib/nginx/modules/ngx_http_js_module.so;' /etc/nginx/nginx.conf
COPY docs-site/scripts/markdown.js /etc/nginx/markdown.js
COPY docs-site/nginx.conf /etc/nginx/conf.d/default.conf

USER 101
EXPOSE 6743
STOPSIGNAL SIGQUIT
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 CMD wget -q -O /dev/null http://127.0.0.1:6743/ || exit 1

CMD ["nginx", "-g", "daemon off;"]

FROM runtime-base AS source-runtime

COPY --from=builder --chown=101:101 /workspace/docs-site/dist/ /usr/share/nginx/html/

FROM runtime-base AS runtime

COPY --from=artifact --chown=101:101 /site/ /usr/share/nginx/html/

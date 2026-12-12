# syntax=docker/dockerfile:1

# ---------------------------------------------------------------------------
# base
# ---------------------------------------------------------------------------
FROM node:22-alpine AS base
WORKDIR /app
RUN apk add --no-cache dumb-init

# ---------------------------------------------------------------------------
# deps — installed once, cached independently of application source changes.
# ---------------------------------------------------------------------------
FROM base AS deps
COPY package.json package-lock.json ./
RUN npm ci

# ---------------------------------------------------------------------------
# builder — `next build` with `output: "standalone"` (already set in
# next.config.ts). NEXT_PUBLIC_* vars are validated by src/shared/config/env.ts
# at module-evaluation time and inlined into the client bundle by Next itself
# — both effects only happen at build time, so they must be real build args,
# not runtime environment variables. Whatever they're set to here is baked
# into this image; changing them later requires rebuilding.
#
# INTERNAL_API_URL is a runtime-only var everywhere else (read fresh from
# process.env by app/api/auth/_lib/backend-fetch.ts on each request, and
# overridden by docker-compose's `environment:` at container start — see
# runner stage below) — but Next's build still statically evaluates every
# route module during "Collecting page data", including that file's
# module-level `if (!INTERNAL_API_URL) throw`. It just needs *some* non-empty
# value here to get through the build; the default below is never what
# actually serves traffic.
#
# ---------------------------------------------------------------------------
FROM base AS builder
ARG NEXT_PUBLIC_API_URL
ARG NEXT_PUBLIC_APP_URL
ARG SESSION_COOKIE_NAME=session
ARG INTERNAL_API_URL=http://localhost:8000/api/v1
ENV NEXT_PUBLIC_API_URL=${NEXT_PUBLIC_API_URL} \
    NEXT_PUBLIC_APP_URL=${NEXT_PUBLIC_APP_URL} \
    SESSION_COOKIE_NAME=${SESSION_COOKIE_NAME} \
    INTERNAL_API_URL=${INTERNAL_API_URL} \
    NODE_ENV=production

COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

# ---------------------------------------------------------------------------
# runner — production image. `output: standalone` traces only the
# node_modules the server actually needs into .next/standalone; `public/`
# and `.next/static` are not part of that trace and must be copied
# separately (standard Next.js standalone layout).
# ---------------------------------------------------------------------------
FROM base AS runner
ENV NODE_ENV=production \
    HOSTNAME=0.0.0.0 \
    PORT=3000
RUN addgroup -S nodejs && adduser -S nextjs -G nodejs

COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs

EXPOSE 3000

ENTRYPOINT ["dumb-init", "--"]
CMD ["node", "server.js"]

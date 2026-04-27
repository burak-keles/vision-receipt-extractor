# ============================================================
# Frontend Dockerfile — Nuxt 4 production build
# ============================================================
FROM node:22-slim AS builder

WORKDIR /app

# Accept build-time API base URL (baked into the static bundle)
ARG NUXT_PUBLIC_API_BASE=http://localhost:8000
ENV NUXT_PUBLIC_API_BASE=${NUXT_PUBLIC_API_BASE}

# Install dependencies
COPY package.json package-lock.json ./
RUN npm ci

# Copy source and build
COPY . .
RUN npm run build

# ============================================================
# Production image — only the built output
# ============================================================
FROM node:22-slim AS runner

WORKDIR /app

# Copy built output from builder
COPY --from=builder /app/.output ./

EXPOSE 3000

ENV NODE_ENV=production

CMD ["node", "server/index.mjs"]

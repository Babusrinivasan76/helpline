# Helpline

A B2B helpdesk / customer-support platform. Internal monorepo.

Five services talk over HTTP and share two internal packages. This is the
codebase used in the "working in large codebases with Claude Code" demo — it
ships with **no AI Layer** so the layer can be built end to end.

## Layout

```
services/
  api/            HTTP gateway — routes, request handling
  auth/           authentication — tokens, password hashing
  billing/        subscriptions + invoicing
  notifications/  outbound email + templating
  search/         ticket search indexing + queries
packages/
  core/           shared domain models + error types
  db/             database connection + repositories
infra/            docker-compose for local dev
scripts/          one-off operational scripts
tests/            cross-service integration tests
```

## Dev

```bash
uv sync
uv run pytest
```

Each service owns its own area. `packages/core` and `packages/db` are imported
by every service — change them carefully.

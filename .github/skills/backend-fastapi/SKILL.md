---
name: backend-fastapi
description: Build or modify the Shopee Clone FastAPI backend, including modular-monolith modules, REST endpoints, authentication, authorization, validation, and service logic. Use for backend code changes or API design.
---

# FastAPI backend workflow

## Inspect before implementing

- Find the actual backend package, module boundaries, dependency manifests, configuration, test setup and route/service/model patterns first.
- The planned modules include auth, users, shops, products, inventory, cart, orders and admin, but do not create or assume these directories until verified.
- Keep a modular monolith: put domain behavior in the appropriate module and reuse existing shared core facilities instead of adding cross-module shortcuts.
- Treat the README endpoint list as illustrative, not an existing API contract. Preserve actual routes unless the request explicitly changes them.

## API and application behavior

- Use typed request/response schemas, explicit validation, dependency injection and repository-standard error responses.
- Keep route handlers thin; put business rules and transaction boundaries in the established service/application layer.
- Derive the authenticated user and role from verified server-side credentials. Never trust a user ID, role, owner ID, amount or status supplied by the frontend as authorization or financial truth.
- Enforce Buyer ownership, Seller-to-Shop ownership, and Admin permissions at the backend boundary.
- Use database transactions for multi-record workflows. For checkout and cancellation invariants, follow the `ecommerce-domain` skill, including atomic shop grouping, inventory changes and concurrency checks.
- Avoid leaking secrets, password hashes, token contents or sensitive internals in responses and logs.

## Authentication

- Email/password and JWT are intended. Hash passwords with an established password-hashing library already used by the project; never store or log plaintext passwords.
- Validate token signature, expiry, issuer/audience if configured, and required subject/claims. Keep access-token authorization independent of client-side role state.
- Google OAuth2/OIDC is planned: verify identity tokens server-side against the expected issuer, audience and signature before linking or creating a local account.
- Refresh token policy (storage, rotation, expiry and revocation) is unresolved in the README. Do not introduce an implicit policy; ask if the task requires refresh behavior.

## Persistence and operations

- Use SQLAlchemy and Alembic patterns that already exist. Schema changes require a corresponding migration when migrations are configured.
- RDS is not connected per the README. Never attempt a live AWS/RDS connection or assume credentials/resources are available; use safe local/test configuration.
- Load configuration from environment/settings and fail clearly for required missing configuration. Do not commit `.env`, passwords, JWT secrets or AWS credentials.
- Add focused tests for changed business logic and endpoint authorization. Run the smallest relevant test/lint/type-check command actually defined in the repository.

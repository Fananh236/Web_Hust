---
name: project-context
description: Establish the Shopee Clone project context, distinguish implemented code from proposals, and choose safe implementation scope. Use when starting a task, planning cross-cutting changes, or when repository status or requirements are unclear.
---

# Project context

## Source of truth

1. Inspect the current repository, its dependency manifests, and existing patterns before designing changes.
2. Use `README.md` for product intent, not as evidence that a feature, endpoint, deployment, or directory already exists.
3. Treat the checked-in code and tests as evidence of current behavior. If code and README disagree, preserve existing behavior and point out the discrepancy.
4. The project is a learning Shopee-like commerce application. The intended stack is Vue 3 + TypeScript + Vite, Vue Router, Pinia, Tailwind CSS and Axios; FastAPI modular monolith; PostgreSQL, SQLAlchemy and Alembic. AWS RDS exists but is not yet connected according to the README.
5. Backend-on-EC2/Docker Compose, frontend-on-S3/CloudFront and product images-on-S3 are intended deployment directions, not proof that deployment is configured.

## Product and role context

- Roles: Buyer, Seller and Admin. A Seller can register without Admin approval, own multiple Shops, manage products, inventory and shop orders.
- A Buyer can place one overall order containing products from multiple Shops.
- Admin is intended to manage users, shops, products, orders, account/shop restrictions and complaints, with audit logging.
- Enforce authorization and account/shop restrictions on the backend, not only in the UI.
- See the `ecommerce-domain` skill for checkout and cancellation invariants.

## Handling unresolved requirements

- The document calls COD the initial payment scope, but its final confirmation section also lists VNPay/ZaloPay. Treat online gateways as unresolved; do not implement or claim them without confirmation.
- Refresh-token storage/revocation, discount rules, shipping-fee calculation, cancellation inventory restoration details, and final repository layout are not fully specified.
- Ask a focused question when a choice materially changes behavior or persisted data. For reversible internal details, follow existing code and document the assumption.
- Never invent package scripts, runtime versions, API contracts, cloud resources, or completed setup. Inspect manifests and source first.

## Working approach

- Keep changes surgical and consistent with existing naming, error handling, localization and architecture.
- Make database and API changes consistent across models, schemas, services, routes, migrations and tests where those layers exist.
- Add focused tests for changed behavior and run the narrowest relevant check available. Report unavailable checks rather than implying success.

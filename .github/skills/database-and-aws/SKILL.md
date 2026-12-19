---
name: database-and-aws
description: Change Shopee Clone PostgreSQL schemas, SQLAlchemy models, Alembic migrations, database configuration, or AWS/RDS/S3/EC2 deployment-related code. Use when persistence or infrastructure is in scope.
---

# Persistence and AWS workflow

## Database changes

- Inspect the actual SQLAlchemy models, database session lifecycle, naming conventions, Alembic configuration and existing migrations before editing.
- Make schema and migration changes together. Preserve existing data where possible; avoid destructive migrations or implicit backfills.
- Use foreign keys and appropriate uniqueness/check constraints for invariants that must hold under concurrent requests. Keep application validation as well.
- Plan multi-shop checkout and cancellation writes transactionally. Use database-appropriate row locking/conditional updates where required to prevent handoff/cancel races, duplicate inventory restoration and overselling.
- Store monetary amounts using the project’s established exact numeric representation, not binary floating point. Reuse its currency/rounding conventions; ask if these are not defined.
- Add indexes only for justified query patterns and align deletion behavior with business ownership/history requirements.

## Configuration and security

- Keep credentials out of source control. Use environment-based settings and safe local/test substitutes; validate required configuration rather than silently defaulting to production-like values.
- Do not connect to AWS or RDS during implementation unless the user explicitly requests an operational action and credentials/permissions are safely available.
- The README says the RDS instance exists but is not yet connected. Assume no application connectivity, network rules or TLS setup are proven.
- Backend-to-RDS traffic should use TLS and private networking. The browser/frontend must never connect directly to PostgreSQL.
- For product images, persist an object key or appropriate URL as specified by the existing design. Validate file type, size and access policy on the server; do not expose AWS credentials to clients.

## Deployment scope

- S3 + CloudFront for the frontend, S3 for product images, and Docker Compose on EC2 are planned, not confirmed infrastructure.
- Make deployment changes only within the requested scope. Do not create public buckets, open broad security-group ingress, or weaken TLS to make a connection work.
- If an operational prerequisite is missing, report it explicitly rather than claiming deployment or connectivity succeeded.

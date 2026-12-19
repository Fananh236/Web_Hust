---
name: testing-and-delivery
description: Validate and deliver Shopee Clone code changes with focused tests, type checks, linting, migrations checks, and clear reporting. Use when implementing behavior or preparing a change for review.
---

# Testing and delivery

## Choose evidence-based checks

- Inspect project manifests and test configuration to identify real commands. Do not guess scripts, tool versions or test paths.
- Run the narrowest checks covering the edited code, then expand only if failures or cross-layer changes require it.
- For backend commerce changes, test relevant ownership/role checks, transaction outcomes, invalid transitions and failure behavior.
- For schema changes, validate migration generation/review and model/schema consistency using tools already configured.
- For frontend changes, run the relevant type-check, lint and component tests if present. Verify API error and loading states where applicable.
- Do not modify unrelated failures. Distinguish failures introduced by the change from pre-existing failures and report the evidence.

## Finish cleanly

- Review the diff for scope, accidental secrets, generated files and consistency across affected layers.
- Update directly related documentation when behavior or setup instructions change.
- Never state that tests, builds, migrations, cloud connectivity or deployment succeeded unless the corresponding check actually ran and passed.
- Summarize changed files, behavior, checks run and any unresolved requirement or blocker in Vietnamese.

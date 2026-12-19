---
name: frontend-vue
description: Implement Shopee Clone frontend features in Vue 3 and TypeScript, including routing, Pinia state, Axios API calls, Tailwind UI, forms, and role-aware screens. Use for frontend changes.
---

# Vue frontend workflow

## Verify the real frontend

- Inspect the existing frontend directory, `package.json`, scripts, router, stores, API clients, component conventions and styling before editing.
- The README proposes Vue 3 + TypeScript + Vite, Vue Router, Pinia, Tailwind CSS and Axios; it does not confirm that these are installed or configured yet.
- Reuse existing components and API abstractions. Avoid inventing endpoints or adding dependencies when current patterns can solve the task.

## API and state

- Treat the backend as the sole authority for identity, roles, ownership, prices, stock and order status. Client-side checks are only for UX; backend authorization remains mandatory.
- Use the established Axios client and error handling. Model API request/response data with TypeScript types and handle loading, empty, success and error states explicitly.
- Do not calculate authoritative checkout totals in the browser or send client totals as trusted values.
- Keep Pinia state scoped and normalized according to existing project patterns; avoid duplicating server state without a clear need.
- Do not place secrets or privileged AWS credentials in frontend code or Vite environment variables.

## Commerce UX

- A cart may contain items from several Shops; present per-Shop grouping and shipping separately when supported by the actual API contract.
- Cancellation UI targets a `shop_order`, not an individual item. Show the server's rejection if the shipment has already been handed to the carrier; do not represent a client-side status check as authoritative.
- Role-aware navigation must not be used as a substitute for API authorization.
- The README is undecided about VNPay/ZaloPay. Do not build gateway-specific UI absent a confirmed contract.

## Quality

- Maintain accessible labels, keyboard behavior and responsive layouts using the repository’s conventions.
- Add/update focused component or store tests if the project has a test setup. Run existing lint, type-check and test scripts relevant to the change; never invent successful results.

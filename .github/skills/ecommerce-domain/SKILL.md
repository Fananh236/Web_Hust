---
name: ecommerce-domain
description: Implement or change Shopee Clone commerce rules for shops, carts, multi-shop checkout, shop orders, shipping, inventory, order cancellation, roles, or admin actions. Use whenever a change affects commerce data or workflows.
---

# Commerce domain invariants

Apply these rules across API, services, persistence and UI. Check current code before mapping them to concrete names or states.

## Multi-shop ownership and checkout

- One Seller may own many Shops. A Shop belongs to its owning Seller; Sellers may manage only their own Shops.
- Products belong to a Shop. An Order belongs to a Buyer and may contain items from several Shops.
- Checkout creates one overall `order`, groups its items by Shop, and creates exactly one `shop_order` per Shop in the same database transaction.
- Calculate and store shipping independently per Shop. The expected COD total is item subtotals plus the sum of shop shipping charges, less any applicable discount. Do not invent a shipping formula or discount behavior if none exists.
- Keep each order item associated with the relevant product and Shop at purchase time. Prefer persisted price/name snapshots if the existing model supports them; verify the project’s established approach before changing its schema.
- Validate cart ownership, product availability, quantities, prices and Shop eligibility on the server. Do not trust client-supplied totals or role claims.

## Cancellation and concurrency

- Cancellation is requested for one `shop_order`, never for an individual item within a Shop. Other shop orders under the same overall order remain unchanged.
- Only the Buyer who owns the overall order may request cancellation.
- Reject cancellation once that Shop has handed the shipment to the carrier. Check the current persisted status inside the transaction and serialize/lock against a concurrent handoff operation using the repository’s database patterns.
- On successful cancellation, restore inventory and update shop-order and overall COD totals consistently and atomically. Prevent duplicate restoration on retries or repeated requests.
- Use explicit valid state transitions. Unknown or invalid transitions must return a repository-consistent error; never silently treat them as success.
- Add tests for multi-shop grouping, partial shop-order cancellation, wrong buyer, post-handoff rejection, inventory/totals and concurrent or repeated requests where test infrastructure permits.

## Roles, restrictions and audit

- Roles are Buyer, Seller and Admin. Seller ownership must be checked against the resource, not just role membership.
- A locked account/shop must be prevented from the appropriate backend actions, even if a request bypasses the frontend.
- Admin operations that lock accounts/shops or handle complaints should follow an auditable pattern if present. Do not omit actor, target, action or outcome from an existing audit mechanism.

## Payment scope

- COD is described as the baseline. VNPay/ZaloPay are mentioned elsewhere but not resolved as an implementation requirement; ask before adding payment-provider flows.
- Keep totals and payment status distinct if the current domain does so. Do not mark an order as paid merely because COD checkout succeeded.

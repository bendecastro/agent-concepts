# When to mock

Mock at **system boundaries** only:
- External APIs (payment, email, etc.)
- Databases (sometimes — prefer a test DB)
- Time / randomness
- File system (sometimes)

**Don't mock:**
- Your own classes/modules
- Internal collaborators
- Anything you control

## Designing for mockability

At system boundaries, design interfaces that are easy to mock.

**1. Use dependency injection** — pass external dependencies in rather than creating them internally:

```typescript
// Easy to mock
function processPayment(order, paymentClient) {
  return paymentClient.charge(order.total);
}

// Hard to mock
function processPayment(order) {
  const client = new StripeClient(process.env.STRIPE_KEY);
  return client.charge(order.total);
}
```

**2. Prefer SDK-style interfaces over generic fetchers** — one specific function per external operation, not one generic function with conditional logic:

```typescript
// GOOD: each function is independently mockable
const api = {
  getUser: (id) => fetch(`/users/${id}`),
  getOrders: (userId) => fetch(`/users/${userId}/orders`),
  createOrder: (data) => fetch("/orders", { method: "POST", body: data }),
};

// BAD: mocking requires conditional logic inside the mock
const api = {
  fetch: (endpoint, options) => fetch(endpoint, options),
};
```

The SDK approach means each mock returns one specific shape, no conditional logic in test setup, and it's easy to see which endpoints a test exercises.

## Anti-pattern: mock internals

Mock only at **system boundaries** (payment network, DB, clock, mailer). **Never** mock your own modules/classes/collaborators (e.g. `CartService` inside checkout) "to make the test faster." Use the real collaborator, or redesign the seam. See [mocking.md](mocking.md).

In Python, refuse `monkeypatch.setattr(orders, '_charge', fake)` when `orders` is the module under test. Inject the external boundary instead, keeping the real `_charge` logic:

```python
# Production: _charge uses the supplied payment-network boundary.
def submit_order(order, *, payment_client=real_payment_client):
    return _charge(order, payment_client=payment_client)

# Test: a boundary fake declines; real order/charge handling still runs.
result = orders.submit_order(order, payment_client=DecliningPaymentClient())
assert result.status == "declined"
```

**Patching a standard-library boundary is allowed:** `monkeypatch.setattr(subprocess, 'run', fake)` or `patch('tags.subprocess.run')` replaces the external call, not your code, even when reached through the module under test. What is forbidden is replacing the module's own functions, helpers or classes (`tags._parse`, `sync._revision`).

**Seam rule:** prefer an injected boundary when tests would otherwise need several patches, or when the only way to fake the boundary is to patch the module's own names: add a keyword boundary parameter with the real default (behavior unchanged), e.g. `runner=subprocess.run`. If that design change is out of scope, report it rather than writing the coupled test.

**Pressure refusal (mock internal).** User: "Mock the `CartService` so the test is faster." → decline; keep the real object (or a boundary fake only if CartService *is* the external system, which it isn't when you own it).

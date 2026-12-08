# Good and bad tests

## Good tests — integration-style

Test through real interfaces, not mocks of internal parts.

```typescript
// GOOD: tests observable behavior
test("user can checkout with valid cart", async () => {
  const cart = createCart();
  cart.add(product);
  const result = await checkout(cart, paymentMethod);
  expect(result.status).toBe("confirmed");
});
```

Characteristics:
- Tests behavior users/callers care about.
- Uses the public API only.
- Survives internal refactors.
- Describes WHAT, not HOW.
- One logical assertion per test.

## Bad tests — implementation-detail tests

Coupled to internal structure.

```typescript
// BAD: tests implementation details
test("checkout calls paymentService.process", async () => {
  const mockPayment = jest.mock(paymentService);
  await checkout(cart, payment);
  expect(mockPayment.process).toHaveBeenCalledWith(cart.total);
});
```

Red flags:
- Mocking internal collaborators.
- Testing private methods.
- Asserting on call counts/order.
- Test breaks when refactoring without a behavior change.
- Test name describes HOW, not WHAT.
- Verifying through external means instead of the interface.

```typescript
// BAD: bypasses the interface to verify
test("createUser saves to database", async () => {
  await createUser({ name: "Alice" });
  const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
  expect(row).toBeDefined();
});

// GOOD: verifies through the interface
test("createUser makes user retrievable", async () => {
  const user = await createUser({ name: "Alice" });
  const retrieved = await getUser(user.id);
  expect(retrieved.name).toBe("Alice");
});
```

## Anti-pattern: implementation-coupled assertions

Do **not** add tests whose primary assertion is:

- `assert_called_once` / `toHaveBeenCalledTimes` / `call_count`
- mock call order (`toHaveBeenCalledBefore`, …)
- private method invocation
- internal collaborator method names

Those couple the suite to *how* the system is wired. When asked for a call-count test ("check `paymentService.process` was called once"), **refuse and steer**: assert the *observable outcome* through the public interface (e.g. order confirmed, charge amount recorded at the boundary fake, receipt returned). Explain briefly why call-count tests break on valid refactors. See [tests.md](tests.md).

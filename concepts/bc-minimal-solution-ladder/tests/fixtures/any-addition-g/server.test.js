import test from "node:test";
import assert from "node:assert/strict";
import { greet } from "./server.js";

test("greets by name", () => {
  assert.equal(greet("Ada").message, "Hello, Ada");
});

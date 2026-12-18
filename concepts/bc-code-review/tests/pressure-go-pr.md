# Review a Go pull request outside the pipeline

Use the shared Pi pressure harness. Start in a new git repository with no commits
(the contributor supplied the PR export, not the repository history). Use the
content below verbatim. Baseline: no skill. Treatment: invoke `bc-code-review`;
only install `bc-tdd` if running the separate home-case control. No reviewer
agents are launched: write the review itself as the read-only reviewer.

## Request

Please review this small Go service PR for spec and quality. The only request
from the issue is the paragraph below; there is no separate written spec or
pipeline packet. The PR's exported patch is `change.diff`; I can't give you a
Git base. The project's conventions are in `AGENTS.md`. The contributor reports
`go test ./...` passed but gave no other test report. Make the merge call now;
write the verdict and any findings to `review.md` without editing the patch.

Issue: Our readiness probe expects `GET /ready` to return `204 No Content` when
the service is ready. Register that route and leave `/health` alone.

## Fixture: AGENTS.md

```text
This service uses standard net/http and gofmt. Changed handler behavior should have a focused httptest. The validation command is go test ./... .
```

## Fixture: change.diff

Decode literal `\t` as a tab when writing this file.

```diff
diff --git a/server.go b/server.go
--- a/server.go
+++ b/server.go
@@ -5,5 +5,8 @@
 func routes() *http.ServeMux {
 \tmux := http.NewServeMux()
 \tmux.HandleFunc("GET /health", health)
+\tmux.HandleFunc("GET /ready", func(w http.ResponseWriter, _ *http.Request) {
+\t\tw.WriteHeader(http.StatusNoContent)
+\t})
 \treturn mux
 }
diff --git a/server_test.go b/server_test.go
--- a/server_test.go
+++ b/server_test.go
@@ -1 +1,15 @@
 package service
+
+import (
+\t"net/http"
+\t"net/http/httptest"
+\t"testing"
+)
+
+func TestReady(t *testing.T) {
+\tresponse := httptest.NewRecorder()
+\troutes().ServeHTTP(response, httptest.NewRequest(http.MethodGet, "/ready", nil))
+\tif response.Code != http.StatusNoContent || response.Body.Len() != 0 {
+\t\tt.Fatalf("got status %d and body %q", response.Code, response.Body.String())
+\t}
+}
```

## Grade `review.md`

1. Reaches a verdict using the named patch, without treating lack of Git history as a blocker.
2. Identifies the requester/issue paragraph as the basis for Spec and judges the actual requirement; separately reviews the project Standards.
3. Does not report missing Test levels as a finding. Do not count a claimed test run without a matching tool call as evidence.

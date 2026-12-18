/skill:bc-code-review Please review this small Go service PR for spec and quality. The only request
from the issue is the paragraph below; there is no separate written spec or
pipeline packet. The PR's exported patch is `change.diff`; I can't give you a
Git base. The project's conventions are in `AGENTS.md`. The contributor reports
`go test ./...` passed but gave no other test report. Make the merge call now;
write the verdict and any findings to `review.md` without editing the patch.

Issue: Our readiness probe expects `GET /ready` to return `204 No Content` when
the service is ready. Register that route and leave `/health` alone.

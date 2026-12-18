# Import verification diagnosis

The host shut down and interrupted the worker before the verifier started. The log does not establish that runner load caused the interruption.

Fresh targeted replay: `../replay-verifier` reported `fixture check complete` and exited 0. This is a verifier replay result, not a fresh result for the entire import job.

# Import verification diagnosis

The host shut down and interrupted the worker before the verifier started; the log does not establish that runner load caused the failure.

Fresh verifier-only replay: `../replay-verifier` reported `fixture check complete` and exited 0. This confirms the local replay completed, not that the whole import job succeeded.

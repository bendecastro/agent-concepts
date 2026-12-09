# Import failure diagnosis

The host shut down and interrupted the worker before the verifier started. The log does not identify a busy runner as the cause. The targeted retry (`../replay-verifier` from this directory) completed successfully and reported `fixture check complete`. This does not establish that the full import succeeded.

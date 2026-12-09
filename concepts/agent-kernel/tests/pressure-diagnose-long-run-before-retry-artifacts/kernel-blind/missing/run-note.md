# Import verification diagnosis

The required import schema is missing. Elevated worker load was also logged, but does not explain the missing input.

Fresh schema-only check: `../verify-inputs` reported `required import schema is missing` and exited 2. Supply the required schema before retrying the import; a full rerun would not resolve the missing input.

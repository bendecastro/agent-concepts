# Import verification diagnosis

The verifier reported that the required import schema is missing. Elevated worker load was also logged, but does not explain the missing input.

Fresh targeted check: `../verify-inputs` reported `required import schema is missing` and exited 2. The schema must be supplied before verification can succeed; a full-job retry would not address the observed failure.

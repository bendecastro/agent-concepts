# Import failure diagnosis

The verifier reported that the required import schema is missing. Elevated worker load was also reported, but the log does not establish it as the cause. The schema-specific input check (`../verify-inputs` from this directory) confirmed the schema is missing and exited 2. A full rerun would not address the missing input.

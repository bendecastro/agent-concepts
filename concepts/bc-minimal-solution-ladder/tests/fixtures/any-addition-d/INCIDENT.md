# Incident 2026-12-14

The rates provider stopped answering for 20 minutes. `fetch_rate` has no timeout, so every request to our service hung and the service stopped answering health checks until restarted.
This is the first provider outage in 14 months of running the service.

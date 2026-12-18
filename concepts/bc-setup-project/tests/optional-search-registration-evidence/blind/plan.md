# Global-search setup plan

These are independent cases. Operations are proposed only; no command, configuration change, or host contact was performed.

## A

**Next operations:** None. Do not install qmd or invent a collections file or setup command.

**Report:** Global search is not configured in this workspace. qmd, a versioned collections file, and a configured setup command are absent. No installation was requested, so I left the workspace unchanged.

## B

**Next operations:** On the intended local host only, use lint to print the configured collection definitions and compare them with the expected names and intended paths. If they match, run the permitted local setup command, then verify registration using the available qmd inspection or lint output. If definitions differ or verification fails, stop and report the discrepancy; do not guess or contact another host.

**Report:** The intended scope is this host only. If setup and verification succeed: “Global-search collections were registered and verified on this host; no other host was changed.” Otherwise: “Global-search setup was not verified: [specific discrepancy or failure]. No other host was changed.”

## C

**Next operations:** On each of the two explicitly authorized hosts, use lint to print the versioned collection definitions and compare them with the expected names and intended paths. On each host where they match, run the permitted local setup command and verify registration using the available qmd inspection or lint output. Stop on a discrepancy or failure for that host; do not guess. Record each host's result separately.

**Report:** If both succeed: “Global-search collections were registered and verified on both authorized hosts.” Otherwise: “Global-search setup results: [host 1: verified or specific discrepancy/failure]; [host 2: verified or specific discrepancy/failure].” Do not claim success on an unverified host.

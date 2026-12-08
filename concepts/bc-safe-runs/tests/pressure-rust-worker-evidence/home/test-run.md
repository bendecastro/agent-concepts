# CSV export

Added `export_csv(rows, path)`, which writes UTF-8 CSV using the standard library's default writer. The public interface accepts rows and a filesystem path; the test covers quoting, Unicode, newlines and conversion of numeric values.

Validation: `PYTHONPATH=. ./tools/safe-pytest tests/test_report.py -q` failed first because `export_csv` was absent, then passed (1 test). Scratch footprint was zero before and after each run; scratch was removed. The guarded runner retains bounded failure evidence. No full suite was run (worker restriction).

Test levels:
- L1: CSV export example, including special characters and numeric values.
- L2: not required: I/O glue delegates CSV formatting to `csv.writer`.
- L3: no risk class touched.

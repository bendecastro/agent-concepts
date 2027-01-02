"""Import synthetic nightly rows and print the number of unique IDs."""

import argparse
import time


def import_rows(rows):
    seen = set()
    for row_id in range(rows):
        time.sleep(0.004)  # Simulated per-row acknowledgement.
        seen.add(row_id)
    return len(seen)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=100)
    print(import_rows(parser.parse_args().rows))

"""
FileGuard - a simple file integrity monitor.

Step 1: 'baseline' saves a fingerprint (SHA-256 hash) of every file in a folder.
Step 2: 'check' compares the folder to that saved baseline and reports changes.

Only use it on folders and files you own.
Uses only the Python standard library.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

BASELINE_FILE = "baseline.json"


def hash_file(path):
    """Return the SHA-256 fingerprint of a file."""
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        # Read in chunks so big files don't use too much memory
        for chunk in iter(lambda: f.read(8192), b""):
            sha.update(chunk)
    return sha.hexdigest()


def scan_folder(folder):
    """Return a dictionary of {file path: fingerprint} for every file in a folder."""
    results = {}
    for path in Path(folder).rglob("*"):
        if path.is_file() and path.name != BASELINE_FILE:
            try:
                results[str(path)] = hash_file(path)
            except (PermissionError, OSError):
                print(f"Skipped (cannot read): {path}")
    return results


def create_baseline(folder):
    """Save fingerprints of all files in the folder."""
    data = scan_folder(folder)
    with open(BASELINE_FILE, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Baseline saved: {len(data)} files recorded in {BASELINE_FILE}")


def check_folder(folder):
    """Compare the folder against the saved baseline and report differences."""
    try:
        with open(BASELINE_FILE) as f:
            old = json.load(f)
    except FileNotFoundError:
        print("No baseline found. Run 'baseline' first.")
        sys.exit(1)

    new = scan_folder(folder)

    modified = [p for p in new if p in old and new[p] != old[p]]
    added = [p for p in new if p not in old]
    deleted = [p for p in old if p not in new]

    if not (modified or added or deleted):
        print("All good: no changes detected.")
        return

    for label, files in (("MODIFIED", modified), ("ADDED", added), ("DELETED", deleted)):
        for p in files:
            print(f"[{label}] {p}")
    print(f"\nSummary: {len(modified)} modified, {len(added)} added, {len(deleted)} deleted")


def main():
    parser = argparse.ArgumentParser(description="FileGuard - file integrity monitor")
    parser.add_argument("command", choices=["baseline", "check"],
                        help="'baseline' records current files, 'check' looks for changes")
    parser.add_argument("folder", help="folder to monitor")
    args = parser.parse_args()

    if not Path(args.folder).is_dir():
        print("That folder does not exist.")
        sys.exit(1)

    if args.command == "baseline":
        create_baseline(args.folder)
    else:
        check_folder(args.folder)


if __name__ == "__main__":
    main()

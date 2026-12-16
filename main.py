#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner - entry validator and writer.

Validates the one-line bank text, writes it to the output directory,
reads it back, and compares it with the committed entry.txt.
Prints RESULT: PASS or RESULT: FAIL and exits 0 or 1.
"""

import os
import re
import sys

# The entry: one funny line a bank account sends its owner at 2 a.m.
# after an impulse purchase. Voice of the account itself.
ENTRY = (
    "2:04 AM: You robbed me of Rp189,000 for a mechanical keyboard "
    "'for productivity.' Balance Rp41,200. Rent due in 9 days. "
    "May it type 'sorry' faster than the landlord knocks."
)

MAX_LEN = 180


def script_dir():
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(script_dir(), "output")


def validate(line):
    errors = []
    if "\n" in line or "\r" in line:
        errors.append("entry must be a single line")
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        errors.append("entry must be ASCII only")
    if len(line) > MAX_LEN:
        errors.append(f"entry is {len(line)} chars, limit is {MAX_LEN}")
    if not line.endswith("."):
        errors.append("entry must end with a period")
    if not re.search(r"\b2:\d{2}\s*AM\b", line):
        errors.append("entry must state the 2 a.m. time")
    if "Rp189,000" not in line:
        errors.append("entry must state the purchase amount Rp189,000")
    if "Rp41,200" not in line:
        errors.append("entry must state the remaining balance Rp41,200")
    low = line.lower()
    if "rent" not in low or "9 days" not in low:
        errors.append("entry must state the consequence: rent due in 9 days")
    if "robbed me" not in low:
        errors.append("entry must keep the robbed-account voice ('robbed me')")
    if "for productivity" not in low:
        errors.append("entry must quote the verbatim excuse 'for productivity'")
    if "  " in line:
        errors.append("entry must not contain double spaces")
    # Punchline must sit in the final clause, tied to the consequence.
    final_clause = line.rstrip(".").rsplit(". ", 1)[-1].lower()
    if "sorry" not in final_clause or "landlord" not in final_clause:
        errors.append("final clause must carry the punchline ('sorry' + landlord)")
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        print("RESULT: FAIL")
        return 1

    committed_path = os.path.join(script_dir(), "entry.txt")
    try:
        with open(committed_path, "r", encoding="ascii") as fh:
            committed = fh.read().rstrip("\r\n")
    except OSError as exc:
        print(f"FAIL: cannot read committed entry.txt: {exc}")
        print("RESULT: FAIL")
        return 1

    if committed != ENTRY:
        print("FAIL: committed entry.txt does not match ENTRY in main.py")
        print(f"  committed: {committed!r}")
        print(f"  ENTRY:     {ENTRY!r}")
        print("RESULT: FAIL")
        return 1

    out_dir = output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="ascii", newline="\n") as fh:
            fh.write(ENTRY + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass  # mode verified below; some filesystems reject chmod
        mode = os.stat(out_path).st_mode & 0o777
        if mode != 0o644:
            print(f"FAIL: output entry.txt mode is {mode:04o}, expected 0644")
            print("RESULT: FAIL")
            return 1
        with open(out_path, "r", encoding="ascii") as fh:
            written = fh.read().rstrip("\r\n")
    except OSError as exc:
        print(f"FAIL: cannot write output entry.txt: {exc}")
        print("RESULT: FAIL")
        return 1

    if written != ENTRY or written != committed:
        print("FAIL: written entry.txt does not match the validated entry")
        print("RESULT: FAIL")
        return 1

    print(f"Entry ({len(ENTRY)}/{MAX_LEN} chars): {ENTRY}")
    print(f"Wrote: {out_path}")
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

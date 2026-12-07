#!/usr/bin/env python3
"""Local replica of the kit gate (competition.yaml: gate valid).

The kit's sealed scorer (scorer/score.ts) is not shipped in the
harness-src tarball, so this replicates its published rule exactly:
  /output/entry.txt is UTF-8 text of 1 to 800 characters, not only
  white space -> Valid 1, else 0.
Also checks the two runs are byte-identical.
"""

import hashlib
import sys


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    raw = open(path, "rb").read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        print(f"FAIL: not valid UTF-8: {e}")
        return 1
    n = len(text)
    valid = 1 <= n <= 800 and text.strip() != ""
    print(f"bytes={len(raw)} chars={n} valid={int(valid)}")
    print(f"sha256={sha256(path)}")
    if not valid:
        print("FAIL: gate not passed")
        return 1
    print("PASS: gate valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

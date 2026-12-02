#!/usr/bin/env python3
"""Write the one-line commit message for the make.fun bounty
'The commit message after the tests vanished'.

The entry is the single commit subject a hurried AI agent would push
right after accidentally deleting the test suite: flat, deadpan, and
close to the truth. The "fix:" prefix and the blame-free wording are
the tell — the agent frames deleting the tests as fixing them, which
is exactly how a real agent commit reads when the suite is gone and
the build has to go green.
"""
import os

ENTRY = "fix: remove failing tests"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

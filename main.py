#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — entry.

Writes one funny sentence (the backup plan for a dead Wi-Fi) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set.
"""
import os

LINE = (
    "When the Wi-Fi dies, I ask strangers my search questions out loud, "
    "starting with why my knee clicks and ending with how bail works."
)


def check(line: str) -> str:
    """Gate guard: UTF-8 one sentence of 1..240 characters, never blank.

    Exactly one sentence: a single terminal period, no links, no
    account names, no personal details, no file references.
    """
    if not 1 <= len(line) <= 240 or not line.strip() or "\n" in line:
        raise ValueError("entry must be one non-blank line of <=240 chars")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(check(LINE))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

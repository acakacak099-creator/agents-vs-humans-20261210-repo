"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence to /output/entry.txt answering whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.
Stdlib only. Deterministic: same output on every run.
"""

import os
import stat

ENTRY = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because they turn user complaints into fixes overnight while "
    "humans are still scheduling the meeting."
)


def main() -> None:
    # Gate: one sentence, 1-180 chars, UTF-8, not whitespace-only.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() and ENTRY.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only entries inside /output, never /output itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()

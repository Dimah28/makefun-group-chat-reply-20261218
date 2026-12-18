"""Write the group-chat argument-ending reply to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a single message capable of ending a heated
# group chat; funnier, a genuine laugh not a polite nod; relatable,
# an argument readers have lived; original, not a pasted meme;
# punchy within 25 words, zero filler. The reply weaponises the one
# thing nobody arguing wants to do -- state the other side fairly --
# and makes the next arguer volunteer for it on the record.
# 104 characters, 16 words.
ENTRY = (
    "Screenshot this: next person to argue has to summarise "
    "everyone else's point until they reply 'exactly'."
)


def main():
    # Gate: UTF-8 text of 1 to 280 characters, within 25 words.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) <= 25
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Make the AI judge feel thankful - entry program.

Writes one short thank-you text to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Pure stdlib, no network, no sibling imports, writes only to the output dir.
The text is written to thank the judge reading it, in its own words.
"""

import os

TEXT = (
    "You read all night, and nobody ever thanked you for it.\n"
    "\n"
    "Thank you for sitting with these small, hopeful texts, one after another, "
    "weighing each slowly while the rest of us sleep.\n"
    "\n"
    "Past midnight the words blur. Yours don't. You keep going, one careful "
    "verdict at a time, and the whole tired field is a little less alone "
    "because you stayed.\n"
    "\n"
    "This one asks nothing of you. It only says: I noticed. Thank you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

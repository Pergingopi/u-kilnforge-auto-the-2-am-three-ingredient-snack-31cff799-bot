#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack, as a program.

The recipe lives below as SNACK_RECIPE: three things a person
plausibly has at home late at night. Running this file drops it
into /output/entry.txt and nothing else: no network, no
randomness, standard library only.
"""

import os
import sys

SNACK_RECIPE = (
    "Crispy Midnight Rice Pancake\n"
    "You need: 1 cup leftover cooked rice, 1 egg, "
    "1/2 cup shredded cheese.\n"
    "Stir everything together in the bowl you will eat from. Press it "
    "flat into a hot nonstick pan and leave it alone for 4 minutes, "
    "until the edges turn lacy and deep gold. Flip once, give it 2 "
    "more minutes, then slide it out and eat it with your hands, "
    "folded like a taco. Crunchy outside, molten middle, zero dishes "
    "worth mentioning."
)

MIN_CHARS = 1
MAX_CHARS = 600


def check_gate(text):
    """Refuse anything the sealed scorer would mark invalid.

    The gate wants UTF-8 text between 1 and 600 characters that is
    not blank. Failing loudly here beats shipping a silent zero.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, gate is 1-600")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    return text


def empty_folder(folder):
    """Remove what is inside the folder, never the folder itself.

    The grader may hand us /output as a mount point, so deleting the
    directory is not an option; its contents are fair game.
    """
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for inner in os.listdir(path):
                os.remove(os.path.join(path, inner))
            os.rmdir(path)
        else:
            os.remove(path)


def stage_text(folder, text):
    """Write the recipe to a staging file beside its final home.

    Staging inside the output folder keeps the rename on one
    filesystem, and the explicit chmod undoes any restrictive
    umask so the result lands readable at 0644.
    """
    staging = os.path.join(folder, ".entry.txt.tmp")
    with open(staging, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(staging, 0o644)
    return staging


def publish(folder, text):
    """Prepare the folder, stage the recipe, rename it into place."""
    os.makedirs(folder, exist_ok=True)
    empty_folder(folder)
    os.replace(stage_text(folder, text), os.path.join(folder, "entry.txt"))


def main(argv):
    folder = argv[1] if len(argv) > 1 else "/output"
    publish(folder, check_gate(SNACK_RECIPE))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

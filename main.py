"""Write the sleepy owl barista image to the entry file.

One frozen moment: a tiny ruffled owl in a cafe apron, one eye
half-shut, tongue out in concentration, pouring steamed milk into
a mug where a hilariously crooked heart is forming.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
# Gate: whole PNG or JPEG, at most 1 MiB and 1024 by 1024.
TARGET = "/output/entry.png"


def main() -> None:
    """Copy the bundled JPEG to the gate's entry path."""
    # Both grader runs copy identical bytes.
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()

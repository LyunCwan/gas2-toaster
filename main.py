"""The toaster explains itself, in its own first-person voice.

Specific grudges carry the joke: the setting, the frozen bread, and the
crumb tray nobody has emptied since March. The charcoal is a complaint,
not an accident.
"""

import os

LINE = (
    "You set me to 6, fed me frozen bread, and haven't emptied my "
    "crumb tray since March \u2014 I didn't burn breakfast, I filed a "
    "complaint in charcoal."
)


def main() -> None:
    # The gate: one line, 1 to 160 characters.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

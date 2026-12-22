#!/usr/bin/env python3
"""Write the one-line egg breakfast upgrade (171 chars) to /output/entry.txt.

One egg, one smart addition: chili crisp used as the frying fat, so the
edges crisp in garlicky, tingling oil while the yolk stays molten.
"""

ENTRY = (
    "Fry one egg in a spoonful of sizzling chili crisp until the edges "
    "blister lacy-crisp and the yolk stays molten, then spoon that "
    "garlicky, tingling red oil over every bite."
)


def main() -> None:
    import os

    assert 1 <= len(ENTRY) < 180 and "\n" not in ENTRY
    assert "http" not in ENTRY and "#" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

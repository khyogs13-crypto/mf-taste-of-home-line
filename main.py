"""Taste of Home entry: one dish, one trick, one line."""

import os

LINE = (
    "Mom's beef rendang: toast 3 tablespoons of grated coconut until "
    "mahogany, pound it in for the last 10 minutes—dark, sticky, and "
    "suddenly every auntie claims she taught her."
)


def write_entry() -> str:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE, "one clean line only"
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    written = write_entry()
    print(LINE)
    print(f"{len(LINE)} characters -> {written}")

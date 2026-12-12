"""A one-line excuse for being late that deserves to work: the cat
sat on the shoes, passed judgement, and the negotiation cost a bus.
"""

import os

LINE = (
    "I left on time, but my cat sat on my shoes, judged my life choices, "
    "and by the time we finished negotiating, the bus had filed for divorce."
)


def late_excuse() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 139 characters, cat included


if __name__ == "__main__":
    late_excuse()

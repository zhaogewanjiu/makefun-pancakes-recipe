"""One-line recipe for the perfect pancakes: dry, wet, rest, flip on bubbles.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "250g flour, 1 Tbsp baking powder, 1 Tbsp sugar, 1/2 tsp salt; fold in 300ml milk, 1 egg, 2 Tbsp melted butter, lumps OK; rest 10 min; medium-low pan, flip when bubbles pop, 1 min more; salted butter."
CAP = 200


def write_entry():
    assert len(LINE) == 199, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()

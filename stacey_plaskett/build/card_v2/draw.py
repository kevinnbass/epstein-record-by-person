#!/usr/bin/env python3
"""Draw the two cards since January 2027 again and compare them with this folder's files.

    python3 -IB build/card_v2/draw.py [--out NEW_FOLDER]

They are the cards of build/draw_card.py, drawn by the same program from the same tables. Only the line under the title is new, in the two settings files beside this one."""
import argparse
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import draw_card

FOLDER = HERE.parent.parent
CARDS = {"card_settings.json": {"CARD.png": "CARD__v2.png", "ALT.txt": "ALT__v2.txt"}, "card_claim_settings.json": {"CARD.png": "CARD_CLAIM__v2.png", "ALT.txt": "ALT_CLAIM__v2.txt"}}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path)
    a = cli.parse_args()
    pictures, made, wrong = {p.name: p.read_bytes() for p in sorted((FOLDER / "page").glob("*"))}, {}, []
    for file, names in CARDS.items():
        old, new = (json.loads((folder / file).read_text(encoding="utf-8")) for folder in (HERE.parent, HERE))
        old["card"]["under"] = new["card"]["under"]
        if old != new:
            raise SystemExit("more than the line under the title is new: " + file)
        tables = {n: (FOLDER / f"tables/{n}.tsv").read_bytes() for n in draw_card.claim_tables(new)}
        drawn = draw_card.outputs(new, tables, pictures)
        made.update({mine: drawn[name] for name, mine in names.items()})
    if a.out:
        if a.out.resolve().is_relative_to(FOLDER):
            raise SystemExit("use a new folder outside this one")
        a.out.mkdir(parents=True, exist_ok=True)
        for name, data in made.items():
            (a.out / name).write_bytes(data)
    for name, data in sorted(made.items()):
        same = (FOLDER / name).is_file() and (FOLDER / name).read_bytes() == data
        print("SAME " if same else "OTHER", name)
        wrong += [] if same else [name]
    if wrong:
        raise SystemExit("card_v2: DIFFERENT " + ", ".join(wrong))
    print("card_v2: PASS")


if __name__ == "__main__":
    main()

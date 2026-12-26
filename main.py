"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Writes one sentence to /output/entry.txt: the excuse a houseplant
gives its owner for dying while the owner was away on holiday.
Standard library only, no network.

Judge brief, in order: (1) on subject -- a houseplant's excuse for
dying while the owner was on holiday; (2) makes a reader laugh out
loud -- sharp surprise or absurd twist, past a polite smile;
(3) the plant's own voice -- wry, petty or wounded, on water,
sunlight, root rot or neglect while the owner was away; (4) one
clean sentence that lands fast; (5) fresh, specific wording, no
stock plant puns or recycled excuses.

Two candidates were written against that brief:

Winner (shipped): the plant did not die of thirst but of
embarrassment, because the sitter watered the fake fern twice,
complimented its health, and never once looked at the real plant.
The modal field will plead thirst, the neighbour, the cat, or the
self-watering spike; this one takes the wounded-ego angle instead,
with one concrete scene, one reversal (thirst -> embarrassment),
and the punchline in the last words.

Runner-up (not submitted): "You left me with a self-watering spike
and a note saying back Sunday; the spike emptied itself into the
saucer on day one, so I spent your holiday sipping the carpet."
Funny, but the spike-gadget premise is the one half the field will
use, and its laugh arrives a beat earlier and softer.
"""

import os

ENTRY = (
    "I didn't die of thirst, I died of embarrassment: your sitter "
    "watered the fake fern twice, complimented its health, and "
    "never once looked at me."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space,
    # and a single sentence (one full stop, at the end).
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and ENTRY.endswith(".")
    assert ENTRY.count(".") == 1, ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

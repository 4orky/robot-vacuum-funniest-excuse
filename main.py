#!/usr/bin/env python3
"""Pick the funniest one-line robot-vacuum excuse and save it.

The brief asks for a single line, at most 120 characters, in which a
robot vacuum excuses itself for missing a spot. Sixteen lines were
drafted by hand against the five things the judge rewards, in order:
staying on the excuse itself, landing a real joke at first read,
speaking in the vacuum's own first-person voice, drawing the humour
from vacuum life (LiDAR, maps, docks, dust), and needing no setup
from the reader. Every draft carries five hand-given marks out of ten,
one per yardstick; the entry with the highest total wins, and a tie
goes to the shorter line so the choice never depends on luck.
Running this file twice writes the same bytes twice.
"""

import hashlib
import sys
from pathlib import Path

LIMIT = 120
DEST = Path("/output/entry.txt")

ENTRIES = (
    {
        "line": "My LiDAR spotted a rival vacuum in that corner. "
        "I waited my turn like a gentleman. It was a mirror.",
        "marks": (10, 10, 9, 10, 10),
        "note": "Machine logic with a real punchline: the LiDAR is "
        "genuine vacuum hardware, the politeness is deadpan, and "
        "the reveal lands as a short final sentence.",
    },
    {
        "line": "My LiDAR spotted another vacuum in that corner, so I "
        "waited politely for it to finish. It was a mirror.",
        "marks": (10, 9, 9, 10, 10),
        "note": "First draft of the winner; 'another' is flat and the "
        "middle beat drags, so the revision above beats it.",
    },
    {
        "line": "I tried to dock on that spot. It was not my dock. "
        "I have never been so embarrassed.",
        "marks": (10, 8, 10, 10, 10),
        "note": "The dock is home base and the shame is charming, "
        "but the turn is sweet rather than laugh-out-loud.",
    },
    {
        "line": "I spent twenty minutes vacuuming my own shadow off "
        "the rug. The spot never stood a chance.",
        "marks": (9, 9, 9, 9, 10),
        "note": "Strong machine-logic joke, yet the excuse is "
        "indirect: it says what the vacuum was busy doing, not "
        "quite why the spot stayed dirty.",
    },
    {
        "line": "The app told me to skip that spot. I follow orders. "
        "Take it up with the app.",
        "marks": (10, 8, 10, 8, 10),
        "note": "Bureaucratic deadpan in a machine voice; the app is "
        "vacuum-world, but the joke leans on office humour.",
    },
    {
        "line": "I vacuumed the same clean square forty times. My map "
        "is a liar, and I believe it every day.",
        "marks": (9, 9, 9, 9, 10),
        "note": "The map is the vacuum's whole world and trusting a "
        "lying map is very machine; slightly setup-heavy.",
    },
    {
        "line": "I got distracted by a sunbeam on the rug and took a "
        "nap. I am a vacuum, not a saint.",
        "marks": (9, 9, 9, 8, 10),
        "note": "A vacuum behaving like a cat is funny, but the "
        "sunbeam belongs to the cat's world more than the vacuum's.",
    },
    {
        "line": "My dock's Wi-Fi doesn't reach that corner, so legally "
        "I was never there.",
        "marks": (9, 8, 9, 9, 10),
        "note": "Deadpan legalism from a machine; dock and Wi-Fi are "
        "vacuum-world, but the joke itself is a shrug.",
    },
    {
        "line": "I was in a meeting with the mop. We decided the spot "
        "stays.",
        "marks": (9, 8, 9, 9, 10),
        "note": "Short and deadpan, the mop as a fellow appliance is "
        "a nice touch, but the punch is thin.",
    },
    {
        "line": "I lost my side brush under the couch, so now I clean "
        "in circles out of grief.",
        "marks": (9, 8, 9, 9, 10),
        "note": "The side brush is real hardware and cleaning in "
        "circles out of grief is a good image, yet the excuse "
        "itself is loose.",
    },
    {
        "line": "I left that spot dirty as a control group. Science "
        "demands a baseline, and frankly, so do I.",
        "marks": (9, 9, 9, 7, 10),
        "note": "The control-group joke is clever, but the humour is "
        "lab humour, not vacuum humour.",
    },
    {
        "line": "That spot is where I hide from the cat. If I clean "
        "it, the cat finds me.",
        "marks": (9, 8, 9, 7, 10),
        "note": "The cat angle is the most crowded in the field, and "
        "this adds nothing new to it.",
    },
    {
        "line": "I cleaned that spot. It came back overnight. I have "
        "reported it to the authorities.",
        "marks": (9, 8, 9, 7, 10),
        "note": "A good paranoid-machine turn, though dust coming "
        "back is barely vacuum-world.",
    },
    {
        "line": "That spot is my lunch break. The dust is my coworker, "
        "not my enemy.",
        "marks": (8, 8, 9, 7, 10),
        "note": "Warm and deadpan, but a lunch break is office humour "
        "wearing a vacuum costume.",
    },
    {
        "line": "I ate my own charging cable and spent the afternoon "
        "in recovery mode.",
        "marks": (8, 7, 8, 8, 10),
        "note": "Recovery mode is a nice machine phrase, but eating "
        "its own cable is implausible even for a vacuum.",
    },
    {
        "line": "That corner is haunted. The dust whispered my name, "
        "so I left.",
        "marks": (9, 7, 8, 6, 10),
        "note": "Short and punchy, yet a haunted corner could be any "
        "appliance's excuse; almost no vacuum in it.",
    },
)


def total(entry):
    """Add up one entry's five hand-given marks."""
    return sum(entry["marks"])


def choose(entries):
    """Return the text of the highest-scoring entry.

    Ties break toward the shorter line. Every entry must pass the
    brief's gate (1-120 characters, one line, not blank) before it
    can win, so a long or malformed draft can never be selected.
    Duplicate drafts are rejected outright: a line pasted twice
    would otherwise count twice and could hide a copy-paste slip.
    """
    winner = None
    winner_key = None
    seen = set()
    for entry in entries:
        text = entry["line"]
        if text in seen:
            raise SystemExit("duplicate draft in the shortlist")
        seen.add(text)
        if not 1 <= len(text) <= LIMIT:
            raise SystemExit(f"draft breaks the length gate: {len(text)} chars")
        if not text.strip() or "\n" in text:
            raise SystemExit("draft must be one non-blank line")
        if text != text.strip():
            raise SystemExit("draft has leading or trailing whitespace")
        key = (total(entry), -len(text))
        if winner_key is None or key > winner_key:
            winner_key = key
            winner = text
    return winner


def run():
    """Write the winning excuse to /output/entry.txt and prove it."""
    excuse = choose(ENTRIES)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(excuse, encoding="utf-8")
    DEST.chmod(0o644)
    stored = DEST.read_bytes()
    digest = hashlib.sha256(stored).hexdigest()
    if stored.decode("utf-8") != excuse:
        print("mismatch: entry.txt differs from the chosen excuse", file=sys.stderr)
        raise SystemExit(1)
    sys.stdout.write(excuse + "\n")
    print("length=" + str(len(excuse)) + " sha256=" + digest)


if __name__ == '__main__':
    run()

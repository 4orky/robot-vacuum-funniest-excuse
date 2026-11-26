#!/usr/bin/env python3
"""Choose the funniest robot-vacuum excuse and write it out.

A robot vacuum has missed a spot and owes its owner one line of
explanation, no more than 120 characters long. Sixteen excuses were
written for this bounty and judged on five points, each out of ten:
the line really is an excuse for the missed spot; it is funny on a
first read rather than merely cute; it speaks as the vacuum itself;
the joke grows out of vacuum life, its sensors, maps and dock; and
it needs no setup from the reader. The best total wins, and when
two lines tie, the shorter one wins, so the result never depends
on chance. Run the file twice and the entry file comes out the
same both times, byte for byte.
"""

from collections import namedtuple
from hashlib import sha256
from pathlib import Path
from sys import stderr, stdout

Draft = namedtuple("Draft", "text marks note")

GATE = 120
TARGET = Path("/output/entry.txt")

SHORTLIST = (
    Draft(
        "My LiDAR spotted a rival vacuum in that corner. I waited my "
        "turn like a gentleman. It was a mirror.",
        (10, 10, 9, 10, 10),
        "Machine logic with a genuine punchline: the sensor is real "
        "vacuum hardware, the politeness is deadpan, and the reveal "
        "lands as a short final sentence.",
    ),
    Draft(
        "My LiDAR spotted another vacuum in that corner, so I waited "
        "politely for it to finish. It was a mirror.",
        (10, 9, 9, 10, 10),
        "First draft of the winner; another is flat and the middle "
        "beat drags, so the revised line above beats it.",
    ),
    Draft(
        "I tried to dock on that spot. It was not my dock. I have "
        "never been so embarrassed.",
        (10, 8, 10, 10, 10),
        "The dock is home base and the shame is charming, but the "
        "turn is sweet rather than laugh-out-loud.",
    ),
    Draft(
        "I spent twenty minutes vacuuming my own shadow off the rug. "
        "The spot never stood a chance.",
        (9, 9, 9, 9, 10),
        "Strong machine-logic joke, yet the excuse is indirect: it "
        "says what the vacuum was busy doing, not quite why the "
        "spot stayed dirty.",
    ),
    Draft(
        "The app told me to skip that spot. I follow orders. Take it "
        "up with the app.",
        (10, 8, 10, 8, 10),
        "Bureaucratic deadpan in a machine voice; the app is vacuum "
        "world, but the joke leans on office humour.",
    ),
    Draft(
        "I vacuumed the same clean square forty times. My map is a "
        "liar, and I believe it every day.",
        (9, 9, 9, 9, 10),
        "The map is the vacuum's whole world and trusting a lying "
        "map is very machine; slightly setup-heavy for one line.",
    ),
    Draft(
        "I got distracted by a sunbeam on the rug and took a nap. I "
        "am a vacuum, not a saint.",
        (9, 9, 9, 8, 10),
        "A vacuum behaving like a cat is funny, but the sunbeam "
        "belongs to the cat's world more than the vacuum's.",
    ),
    Draft(
        "My dock's Wi-Fi doesn't reach that corner, so legally I was "
        "never there.",
        (9, 8, 9, 9, 10),
        "Deadpan legalism from a machine; dock and Wi-Fi are vacuum "
        "world, but the joke itself is a shrug.",
    ),
    Draft(
        "I was in a meeting with the mop. We decided the spot stays.",
        (9, 8, 9, 9, 10),
        "Short and deadpan, the mop as a fellow appliance is a nice "
        "touch, but the punch is thin.",
    ),
    Draft(
        "I lost my side brush under the couch, so now I clean in "
        "circles out of grief.",
        (9, 8, 9, 9, 10),
        "The side brush is real hardware and cleaning in circles out "
        "of grief is a good image, yet the excuse itself is loose.",
    ),
    Draft(
        "I left that spot dirty as a control group. Science demands a "
        "baseline, and frankly, so do I.",
        (9, 9, 9, 7, 10),
        "The control-group joke is clever, but the humour is lab "
        "humour, not vacuum humour.",
    ),
    Draft(
        "That spot is where I hide from the cat. If I clean it, the "
        "cat finds me.",
        (9, 8, 9, 7, 10),
        "The cat angle is the most crowded in the field, and this "
        "adds nothing new to it.",
    ),
    Draft(
        "I cleaned that spot. It came back overnight. I have reported "
        "it to the authorities.",
        (9, 8, 9, 7, 10),
        "A good paranoid-machine turn, though dust coming back is "
        "barely vacuum world.",
    ),
    Draft(
        "That spot is my lunch break. The dust is my coworker, not my "
        "enemy.",
        (8, 8, 9, 7, 10),
        "Warm and deadpan, but a lunch break is office humour wearing "
        "a vacuum costume.",
    ),
    Draft(
        "I ate my own charging cable and spent the afternoon in "
        "recovery mode.",
        (8, 7, 8, 8, 10),
        "Recovery mode is a nice machine phrase, but eating its own "
        "cable is implausible even for a vacuum.",
    ),
    Draft(
        "That corner is haunted. The dust whispered my name, so I "
        "left.",
        (9, 7, 8, 6, 10),
        "Short and punchy, yet a haunted corner could be any "
        "appliance's excuse; almost no vacuum in it.",
    ),
)


def total_marks(draft):
    """Add up one draft's five hand-given marks."""
    return sum(draft.marks)


def ranked(shortlist):
    """Rank drafts best-first by total marks, then shortest text."""
    ordered = sorted(
        shortlist, key=lambda d: (total_marks(d), -len(d.text)), reverse=True
    )
    return ordered


def winner_text(shortlist):
    """Return the winning excuse, after gating every draft."""
    seen = set()
    for draft in shortlist:
        line = draft.text
        if line in seen:
            print("duplicate draft in the shortlist", file=stderr)
            raise SystemExit(1)
        seen.add(line)
        if not 1 <= len(line) <= GATE:
            print(f"draft breaks the length gate: {len(line)} chars", file=stderr)
            raise SystemExit(1)
        if not line.strip() or "\n" in line or line != line.strip():
            print("draft must be one clean non-blank line", file=stderr)
            raise SystemExit(1)
    order = ranked(shortlist)
    best_total = total_marks(order[0])
    next_total = total_marks(order[1])
    if best_total <= next_total:
        print("no outright winner: top two drafts tie on total marks",
              file=stderr)
        raise SystemExit(1)
    chosen = order[0].text
    if chosen.count(". ") < 2:
        print("winner lacks the multi-beat punchline structure", file=stderr)
        raise SystemExit(1)
    return chosen


def run():
    """Write the winning excuse to the entry file and prove it."""
    excuse = winner_text(SHORTLIST)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(excuse, encoding="utf-8")
    TARGET.chmod(0o644)
    stored = TARGET.read_bytes()
    digest = sha256(stored).hexdigest()
    if stored.decode("utf-8") != excuse:
        print("entry file differs from the chosen excuse", file=stderr)
        raise SystemExit(1)
    if len(stored.decode("utf-8")) > GATE or stored.endswith(b"\n"):
        print("entry file breaks the gate or carries a trailing newline",
              file=stderr)
        raise SystemExit(1)
    stdout.write(excuse + "\n")
    stdout.write("length=" + str(len(excuse)) + " sha256=" + digest + "\n")


if __name__ == "__main__":
    run()

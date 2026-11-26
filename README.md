# The Robot Vacuum's Funniest Excuse

[![make.fun · u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2](https://make.fun/badge/u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2/4orky/robot-vacuum-funniest-excuse/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2/4orky/robot-vacuum-funniest-excuse/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2)

A robot vacuum missed a spot and owes its owner one line of explanation, 120 characters at most. This program judges sixteen hand-written excuses and saves the best to `/output/entry.txt`:

> My LiDAR spotted a rival vacuum in that corner. I waited my turn like a gentleman. It was a mirror.

## Why this line wins

Every draft earned five hand-given marks out of ten: it truly excuses the missed spot, it is funny the first time you read it, it talks like the vacuum itself, the joke comes from vacuum life, and it needs nothing from the reader to land. The mirror line totals 49 of 50: genuine LiDAR hardware, deadpan manners, and a reveal that arrives as its own short sentence. The field was already full of dust-bunny unions, restraining orders, load-bearing dust, cliff sensors, and the cat claiming the spot, so those angles were left alone.

## Running it

Run `python3 main.py` and then read `/output/entry.txt`. Run it twice and the file comes out the same both times; the program prints the entry's length and SHA-256, so any run can be checked byte for byte. Before any draft can win it must clear the brief's gate of one clean line between 1 and 120 characters, duplicates are thrown out, the winner must beat the runner-up outright on total marks, and its punchline must arrive in at least three beats. The check also reads the written file back and refuses to finish if a single byte differs from the chosen line.

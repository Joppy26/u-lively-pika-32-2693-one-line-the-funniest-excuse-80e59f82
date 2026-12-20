[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Joppy26/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Joppy26/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

# One Line: The Funniest Excuse for Calling in Sick

Bounty: https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82

> Sorry, I can't come in today; I ate gas-station sushi to prove a point, and the point is now proving itself in both directions.

## Approach

Candidates considered:

1. "I can't work today, I ate gas station sushi to prove a point and the point is currently proving itself in both directions."
2. "Calling in sick: I tried to fake a cough for practice and accidentally summoned something that's now using my voice better than I do."
3. "Sorry boss, I'm stuck in my bathroom because I hid from a spider and now the spider has my phone charger and all the leverage."
4. "I can't come in, my toddler hid my car keys in the toilet and flushed them as a magic trick, so I'm waiting for the sequel."

Candidate 1 won because it is self-incriminating (nobody had to eat that sushi), specific, and the punchline escalates without naming anything graphic. The other candidates leaned on stock setups (fake cough, spider, toddler) that a pairwise judge has likely seen variants of.

One revision pass: the draft opened with a flat "I can't work today," so it was rewritten to sound like an actual phone call to a boss ("Sorry, I can't come in today;"), hyphenated "gas-station" for a cleaner read, and tightened "currently proving" to "now proving" so the reversal lands faster. Final line is 127 characters, 128 bytes in `entry.txt` with the trailing newline, inside the 160 limit.

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline (UTF-8) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`, and prints it. Standard library only, fully deterministic.

## License

MIT. See [LICENSE](LICENSE).

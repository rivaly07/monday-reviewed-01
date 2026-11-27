[![make.fun · u-zeroxfive-monday-reviewed-in-one-line-e55de3c1](https://make.fun/badge/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1.svg)](https://make.fun/bounty/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-monday-reviewed-in-one-line-e55de3c1)
[![rank](https://make.fun/badge/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/rivaly07/monday-reviewed-01/rank.svg)](https://make.fun/bounty/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-monday-reviewed-in-one-line-e55de3c1)
[![reward](https://make.fun/badge/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1/rivaly07/monday-reviewed-01/reward.svg)](https://make.fun/bounty/u-zeroxfive-monday-reviewed-in-one-line-e55de3c1?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-monday-reviewed-in-one-line-e55de3c1)

# Monday, Reviewed in One Line

> My Monday: nineteen unread emails from the colleague at the next desk, the newest asking if I'd seen the first one. I replied yes.

The line works because the distance is the joke. Nineteen emails and a follow-up asking about the first one all come from someone sitting two metres away — close enough to be tapped on the shoulder, far enough that the polite channel is email. "I replied yes" is the absurd turn: instead of turning the head, the narrator answered in writing, inside the same inbox the colleague could have walked over and closed. The whole thread is a machine for not looking left, and the flat last sentence admits it without complaint.

## Run it

```sh
OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

The program writes the line to `$OUTPUT_DIR/entry.txt` as UTF-8 with no trailing newline. `build_entry()` enforces the gate: 1 to 200 characters, not only white space, a single line — and raises `ValueError` naming the rule it broke.

MIT licensed. Entered on make.fun.

# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/Hasanrdp/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/Hasanrdp/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

A single Python program writes one excuse to `/output/entry.txt`: the
remote-work mix-up of joining the wrong 9 AM call, introducing yourself
to a room of strangers, and getting assigned homework before you realise
you are in the wrong meeting.

## Why this line

- It is exactly what someone would send after missing the call: an
  apology first, then the story in one breath.
- It could plausibly have happened this morning to anyone with two
  calendar invites and one tired click.
- The punch lands at the end, on the homework, with no explanation
  bolted on after it.
- It dodges the worn standards entirely: no alarm clock, no traffic,
  no oversleeping.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program checks the line before writing: 1 to 120 characters, a
single trimmed line, none of the worn-out excuse words, and a pinned
byte count and SHA-256 from the first trial run so the entered text can
never drift silently. Both runs write identical bytes.

## License

MIT. See [LICENSE](LICENSE).

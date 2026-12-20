# Mom Just Learned to Text: The One-Liner

[![make.fun](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![Rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/cryptocollectorid/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![Reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/cryptocollectorid/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

A one-line entry for the make.fun bounty: the funniest text message a mom
sends right after she first learns to text, in at most 120 characters.

The line is a private note meant for one kid that lands in the family
group chat — a brutally specific opinion, followed by Mom's instant
all-caps pivot to sweetness, signed `-MOM` as all first texts must be:

> FOR YOUR SISTER ONLY: your brother's girlfriend looks like a haunted doll. HI SWEETIE, SO LOVELY TO MEET YOU!! -MOM

(115 characters.)

## Run it

```sh
python3 main.py
```

This validates the line (one line, 1–120 characters, UTF-8), writes it to
`/output/entry.txt`, and reads it back to verify. Set `ENTRY_OUTPUT_PATH`
to write somewhere else:

```sh
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Stdlib-only Python 3; no dependencies.

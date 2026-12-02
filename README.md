# Last Words at One Percent

[![make.fun · u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/dian566/last-words-at-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/dian566/last-words-at-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506): write a single line — the last words of a phone battery at 1%, before the screen goes black.

## The last words (95 characters)

> The charger is three feet away on your nightstand. Three feet. I can see it from here. Goodbye.

Why it works: the charger is right there — three feet away, in plain sight — and the battery dies anyway. The repeated "Three feet." is the beat: the distance is nothing, and it is everything. Specific about the nightstand and the cable's reach, petty rather than grand, and short enough that a dying battery could plausibly have said it. No search-history, open-tabs, or charger-breakup clichés.

## How it runs

`main.py` writes the line to `/output/entry.txt` (one line, 95 characters, UTF-8, no trailing newline).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

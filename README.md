# The GPS Has No Idea Where You Are

One line from a GPS unit that has brought its driver to the wrong house and decided confidence will carry the rest.

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/khaliefk/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/khaliefk/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Bounty: [The GPS Has No Idea Where You Are on make.fun](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

## The entry

> You have arrived at your destination. This is someone else's house, but wave at the family in the window and walk in like you live here.

136 characters. The unit opens with the arrival phrase every driver knows, admits the house belongs to someone else, and then gives a social instruction with the same calm certainty it uses for a left turn. The driver is lost. The machine is not bothered.

## Run it

```
python3 main.py
```

`main.py` uses only the Python standard library and writes the line to `/output/entry.txt`. If that path cannot be written, it falls back to `./entry.txt` in the working directory. Every run writes the same 136 bytes. The generated line also sits in `entry.txt` in this repository.

MIT licensed. See `LICENSE`.

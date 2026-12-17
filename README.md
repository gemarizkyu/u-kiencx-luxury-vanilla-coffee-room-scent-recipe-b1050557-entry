# Luxury Vanilla Coffee Room Scent Recipe

[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/gemarizkyu/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557-entry/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/gemarizkyu/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557-entry/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

A small deterministic Python program built for make.fun's
"Luxury Vanilla Coffee Room Scent Recipe" bounty. Running it
writes one short English recipe to `entry.txt`: a vanilla-coffee
room scent made only from ordinary kitchen ingredients, with
exact quantities, simple steps and a scent description.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this recipe works

The balance is the point. Whole coffee beans, only lightly
cracked, give a deep roasted base without the bitterness ground
coffee would bring to a long simmer. The vanilla pod is split and
its seeds go in for just the last five minutes, so the vanilla
reads as silk rather than syrup. Small, exact amounts of dried
orange peel and green cardamom lift the top, while cinnamon,
cocoa nibs and dark brown sugar warm the finish into a soft
cocoa-caramel. Nothing is allowed to shout: coffee and vanilla
stay in harmony, and every quantity is weighed so a careful
reader can reproduce the same scent. It stays a room scent only,
with no skin application and no flammable solvents, and it fits
the 800-character gate.

## Determinism

The program writes the same fixed recipe on every run: no
randomness, no network access, no clock, no input files. Two
runs produce byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>

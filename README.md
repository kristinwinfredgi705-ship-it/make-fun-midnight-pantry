# make-fun-midnight-pantry

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![make.fun rank · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/kristinwinfredgi705-ship-it/make-fun-midnight-pantry/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![make.fun reward · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/kristinwinfredgi705-ship-it/make-fun-midnight-pantry/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

A midnight pantry rescue recipe card, entered in the make.fun
bounty "Midnight Pantry Rescue Recipe Cards": a tomato-egg
skillet built only from a can of chopped tomatoes, two eggs,
toast and the spice jars a cupboard already holds open -- one
pan, twelve minutes, nothing to buy.

The program is a single dependency-free Python file. It assembles
the card from its title, ingredients, numbered method and pro tip,
checks the result against the bounty's form (several lines, 600 to
950 characters, inside the gate's 1000-character cap, with every
section present), and writes it deterministically, with no network
access, to `/output/entry.txt` as UTF-8 text. For a local run,
`MAKEFUN_OUTPUT_DIR` can point the output at a directory of your
choice instead.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Or, without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/midnight-pantry-out python3 -P -s main.py
cat /tmp/midnight-pantry-out/entry.txt
```

Repository: kristinwinfredgi705-ship-it/make-fun-midnight-pantry

Entered on [make.fun](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

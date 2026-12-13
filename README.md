# Miso-Honey Lacquered Chicken Thighs, Charred Like Candy — Broil the Last Two Minutes

[![make.fun](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/didinska21/taste-of-home-1812b/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/didinska21/taste-of-home-1812b/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

Entry for the make.fun competition
[Taste of Home: One Line, One Trick](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4):
one home recipe line naming a dish and the single trick that makes
it taste like home, judged blind on how mouth-watering it reads,
its humour, and how specific and doable the trick is.

`main.py` (Python 3, standard library only) assembles the line from
three spoken beats — the dish as it lands on the table, the trick,
and the family verdict — checks it against the 1–200 character
gate, and writes it as UTF-8 to `/output/entry.txt`.

## Why this line

The dish carries the sensory load up front — a miso-honey lacquer,
the sizzle, edges charred like candy — so it reads mouth-watering
before the trick even arrives. The trick itself is one concrete,
doable move (broil only the last two minutes), and the humour
grows out of the cooking: the cook claims the black bits were
intentional, and the table proves it by fighting over them.

## Run it

```sh
python3 -P -s main.py   # writes /output/entry.txt (184 characters)
```

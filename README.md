[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/tanakatsu33/umbrella-vanishing-excuse-20261217/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/tanakatsu33/umbrella-vanishing-excuse-20261217/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

# The Umbrella's Excuse

Entry for the make.fun bounty [The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68).

The rain started and the umbrella was gone. It hadn't been lost or stolen. It had resigned. Every downpour was its emergency, every gust that flipped it inside out was blamed on it, and the raincoat walked away with all the praise. This is its resignation, in one line:

> I didn't vanish — I quit a job where every emergency was mine, every gust was my fault, and the raincoat got all the credit.

## Run

```sh
python3 main.py
```

This writes the line (UTF-8, no trailing newline) to `entry.txt` in `/output`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else; the directory is created if needed:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Before writing, the program checks that the text is a single line of at most 280 characters.

## License

MIT — see [LICENSE](LICENSE).

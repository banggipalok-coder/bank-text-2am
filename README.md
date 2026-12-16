# Rp189,000 Keyboard at 2:04 AM, Rp41,200 Left, Rent Due in 9 Days

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/banggipalok-coder/bank-text-2am/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/banggipalok-coder/bank-text-2am/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

Entry for the make.fun bounty "2 A.M. Bank Text: One Liner": one funny line a bank account sends its owner at 2 a.m. after an impulse purchase, under 180 characters, in the account's own voice.

## The line

> 2:04 AM: You robbed me of Rp189,000 for a mechanical keyboard 'for productivity.' Balance Rp41,200. Rent due in 9 days. May it type 'sorry' faster than the landlord knocks.

## Why it lands

The account speaks like a robbery victim robbed by its own owner: an exact 2:04 AM timestamp, Rp189,000 taken for a mechanical keyboard "for productivity," and a balance of exactly Rp41,200. The consequence cannot be taken back — rent is due in 9 days and the money is gone — so the final clause turns the keyboard itself into the apology tool: it had better type "sorry" faster than the landlord knocks.

## Run

```sh
python3 main.py
```

`main.py` validates the line (single line, ASCII, at most 180 characters, ends with a period, and contains the 2 a.m. time, the purchase amount, the remaining balance, and the rent consequence), writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or the first argument, or `/output` if present, else `./output` next to the script) with mode 0644, reads it back, compares it with the committed `entry.txt`, and prints `RESULT: PASS` or `RESULT: FAIL`.

## License

MIT — see [LICENSE](LICENSE).

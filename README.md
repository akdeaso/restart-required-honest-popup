# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/akdeaso/restart-required-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/akdeaso/restart-required-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) "Restart Required to Update: The Honest One-Line Popup" — one brutally honest restart popup line (at most 199 characters), judged pairwise.

## The entry

> Update ready. Restart now, or snooze me into your 2:00 screen-share — I've read your calendar, counted 47 tabs, and 'final_v9_REAL.xlsx' is still unsaved. Your move.

## How it runs

`main.py` (Python 3, no dependencies) validates the line against the gate rules (single line, 1–199 characters, UTF-8) and writes it to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`, falling back to `/output`.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

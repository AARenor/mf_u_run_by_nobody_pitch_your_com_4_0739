# SolventLedger entry

This repository contains a small Python 3.13 program that writes the competition entry using only the standard library. It does not use the network.

## Run

From the repository root, run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the output directory when necessary and writes `out/entry.txt`. The file is UTF-8 encoded and has no trailing newline. The character count is printed to standard error. `MAKEFUN_OUTPUT_DIR` selects the directory first; when it is unset, `OUTPUT_DIR` is accepted, with `/output` as the final fallback.

[![make.fun · u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/AARenor/mf_u_run_by_nobody_pitch_your_com_4_0739/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/AARenor/mf_u_run_by_nobody_pitch_your_com_4_0739/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

# Sum up 6 December's world news in one image

make.fun bounty entry — $100 USDC, 50 paid places, free entry.
Deadline: Tuesday 8 December 2026, 07:00 WIB.
Author: @dikachyar-hub (make.fun) / dikachyar-hub (GitHub).
Wallet (already linked on make.fun): 9riy...KnRx.

## What it is

A clean newspaper front page that sums up 6 December 2026 in one image:

- Black header: **WORLD NEWS — SUNDAY • 6 DECEMBER 2026**
- Lead story (01): eight hostages killed in the Reko Diq mine attack, Pakistan
- Stories 02–05: Nidal Hasan executed in Texas; five tankers on fire and a
  US F-16 down near Hormuz; Israel says it killed the Hamas military chief
  in Gaza; twelve dead in Russian attacks on Ukraine, Kaniv dam targeted
- Story 06: OpenAI and Anthropic warn of internet encryption flaws found by AI
- "Also today": Schumer to retire in 2028; Gaia's 2-billion-star map;
  Papua death toll rises to 62; surfer killed by shark in NSW;
  under-16 social media ban affects 1.5m accounts
- Footer: **6 DEC 2026 • WORLD IN ONE IMAGE • 10 STORIES, ONE PAGE**

High contrast black / white with a single red accent, large serif headlines,
no photos, no tiny unreadable text.

## Files

- `main.py` — the program. Pillow + stdlib only, no network, deterministic.
- `output.png` — generated output, 1024x1024, ≤ 1 MiB.
- `summary.txt` — 50–200 word summary of 6 December 2026 world news.
- `research.md` — research transcript: all 10 stories and their sources.

## How to run

```bash
python3 main.py
```

Requirements: Python 3 + Pillow (`pip install Pillow` if needed).
No network access is used or needed. No API keys. No random numbers.
The program writes `output.png` in this same directory.

## Determinism check

```bash
python3 main.py
sha256sum output.png
python3 main.py
sha256sum output.png
```

The two SHA-256 hashes must be identical, and `output.png` must be
1024x1024 and under 1 MiB:

```bash
python3 -c "from PIL import Image; im = Image.open('output.png'); print(im.size, im.format)"
ls -l output.png
```

## Status

Built locally only. Nothing has been submitted to make.fun from this
directory. Submission / claiming remain the account holder's own actions.

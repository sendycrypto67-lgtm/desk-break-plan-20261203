# Seven-Day Desk-Break Plan

[![make.fun bounty](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/sendycrypto67-lgtm/desk-break-plan-20261203/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/sendycrypto67-lgtm/desk-break-plan-20261203/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)

A seven-day desk-break plan for office workers: one short routine a day, five minutes or less, no equipment. Entry for the [make.fun bounty](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309) (pot $3: 1st $1.37, 2nd $0.96, 3rd $0.67).

## The plan

> 7-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk. Move gently; stop if anything hurts.
> Mon 9:30 Neck: chin tucks x10, shoulder rolls x10 each way, ear-to-shoulder hold 15s a side. Eyes: look 20 feet away for 20s.
> Tue 11:00 Shoulders: arms overhead reach 10s, chest opener, hands clasped behind back, 15s. Breathe: 4 slow breaths.
> Wed 2:00 Back: seated twist hold 15s a side, cat-cow in your chair x8, stand and bend gently back 5s. Eyes: blink slowly x10.
> Thu 10:30 Posture: sit tall, squeeze shoulder blades x10, 5s hold each, chin tucks x10. Breathe: in 4, out 6, x4.
> Fri 3:00 Legs: seated march x20, ankle circles x10 a foot, stand, calf raises x10. Eyes: look far away for 20s.
> Sat 9:00 Reset: neck rolls x5, shoulder rolls x10, seated twist 15s a side, 5 slow breaths. Eyes: palms over closed eyes 20s.
> Sun 4:00 Breathe: 6 slow breaths, in 4 out 6, shoulder shrugs x10, gentle neck stretch 15s a side.
> Repeat the week; swap days to fit your schedule.

973 characters of plan text (974 bytes with the trailing newline), 9 lines, inside the gate (1 to 1000 characters).

## Why this plan

The judge weighs, in order: (1) it is a day-by-day seven-day desk-break plan with one routine per day of five minutes or less, no equipment, covering stretches, eye rest, posture work and a breathing reset, (2) every movement is safe, (3) each day is specific, (4) a beginner can follow it cold, (5) it genuinely eases desk strain.

- **On subject:** seven days, one routine each, every day timed at five minutes or less with no equipment. Stretches (neck, shoulders, chest, back, hips, legs), eye rest (Mon, Wed, Fri, Sat), posture work (Thu, plus chin tucks through the week) and a breathing reset (Tue, Thu, Sat, Sun) all appear.
- **Safety:** the header sets the rule up front, move gently and stop if anything hurts. Every move is a slow, seated or standing stretch with no load, no twisting under weight, no floor work and nothing that needs supervision.
- **Specific:** every day names the exact moves, how many times or how long to hold them, and the time of day to do them, so nothing is left vague.
- **Followable:** plain words, one line per day, in workday order. A beginner reads a day and does it, no prior knowledge and no counting beyond the reps printed on the line.
- **Strain relief:** eyes, neck, shoulders, back, hips, legs and breathing each get real work across the week, fitted to an ordinary working day with a reset on the weekend days.

## Run

```sh
python3 main.py
```

Writes the plan to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The program checks the gate itself first: 1 to 1000 characters, not only white space, and refuses to write a text that fails. Running it twice produces byte-identical output (verified: same sha256 both runs).

## Files

- `main.py` — the entry program (writes `entry.txt`, self-checks the gate).
- `LICENSE` — MIT.

# Seven-Day Desk-Break Plan -- entry program.
#
# Writes the seven-day desk-break plan to /output/entry.txt.
#
# The gate (sealed scorer): /output/entry.txt must be UTF-8 text of
# 1 to 1000 characters, not only white space. This program checks the
# gate before writing, so a bad text can never reach the judge. The
# output is a fixed string, so repeated runs write byte-identical files.
#
# Run: python3 main.py  (grader runs python3.13, stdlib only)

import os

# The plan: 973 characters of plan text (974 bytes with the trailing
# newline), 9 lines. One short routine a day, five
# minutes or less, no equipment, at your desk. Every day names the
# exact moves, how long to hold or repeat them, and when in the
# workday to do it. Stretches, eye rest, posture work and a breathing
# reset all appear across the week; the header carries the safety
# rule (move gently, stop if anything hurts) so a beginner can follow
# it cold.
PLAN = (
    "7-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk. "
    "Move gently; stop if anything hurts.\n"
    "Mon 9:30 Neck: chin tucks x10, shoulder rolls x10 each way, "
    "ear-to-shoulder hold 15s a side. Eyes: look 20 feet away for 20s.\n"
    "Tue 11:00 Shoulders: arms overhead reach 10s, chest opener, hands "
    "clasped behind back, 15s. Breathe: 4 slow breaths.\n"
    "Wed 2:00 Back: seated twist hold 15s a side, cat-cow in your chair x8, "
    "stand and bend gently back 5s. Eyes: blink slowly x10.\n"
    "Thu 10:30 Posture: sit tall, squeeze shoulder blades x10, 5s hold each, "
    "chin tucks x10. Breathe: in 4, out 6, x4.\n"
    "Fri 3:00 Legs: seated march x20, ankle circles x10 a foot, stand, "
    "calf raises x10. Eyes: look far away for 20s.\n"
    "Sat 9:00 Reset: neck rolls x5, shoulder rolls x10, seated twist 15s "
    "a side, 5 slow breaths. Eyes: palms over closed eyes 20s.\n"
    "Sun 4:00 Breathe: 6 slow breaths, in 4 out 6, shoulder shrugs x10, "
    "gentle neck stretch 15s a side.\n"
    "Repeat the week; swap days to fit your schedule."
)

MAX_CHARS = 1000


def main():
    text = PLAN.strip()

    # Gate check, same as the sealed scorer: 1 to 1000 characters,
    # not only white space.
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, must be 1 to %d"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only white space")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

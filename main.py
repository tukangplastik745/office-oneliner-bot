#!/usr/bin/env python3
"""The Office One-Liner Open — entry.

Writes one office-life joke to /output/entry.txt for the make.fun
competition u-anhtan7d123-the-office-one-liner-open-0f603e8f.

Draft pass — candidates scored against the judge's criteria, in the
judge's own order (squarely about office life; a twist the setup
earns; fresh, with none of the stock lines the brief names; tight;
a voice that sounds like a real coworker):

Candidate 1 (the draft carried into this build):
  "Facilities replaced the broken lift button with a sign saying
  'use the stairs'; the stairs now have a queue, a rota, and a man
  called Brian who takes bookings."
  Squarely office life: a facilities fix for a broken lift button.
  The twist is earned by escalation — the workaround grows a fuller
  bureaucracy than the breakdown ever had: a queue, then a rota,
  then a named man, Brian, taking bookings for the stairs. It reads
  like something a coworker reports flatly in the kitchen, and it
  uses none of the stock phrases the judge names (no circling back,
  no per-my-last-email).

Candidate 2 (the alternate drafted alongside it):
  "The 09:00 standup ended at 11:40 because Priya's quick update
  had slides, the slides had a Q&A, and the Q&A booked a follow-up
  meeting for Thursday."
  Also a three-step escalation and specific, but the standup that
  overruns is the most worked seam in office humour, and a meeting
  spawning a meeting is close to a stock line by now.

Verdict: candidate 1. Its setting — facilities, a lift, a sign —
is fresher than another meeting joke, and its bureaucracy
escalates in three concrete steps (queue, rota, Brian) instead of
one repeated gag. Final line below.

Revision pass: the writer now checks the line against the gate
(1-280 chars, not blank) before writing, and writes atomically —
a temp file renamed into place, set to mode 0644 before the rename
so the grader, which reads /output/entry.txt as a different user,
can always read it — then reads the file back and compares it
byte for byte. The entry text is unchanged.
"""

import os

FINAL_LINE = (
    "Facilities replaced the broken lift button with a sign saying "
    "'use the stairs'; the stairs now have a queue, a rota, and a "
    "man called Brian who takes bookings."
)


def main() -> None:
    assert 1 <= len(FINAL_LINE) <= 280, "entry outside the gate"
    assert FINAL_LINE.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FINAL_LINE)
    # A temp file created under a restrictive umask keeps its mode
    # through the rename; set the final mode explicitly so the file
    # lands readable.
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", "rb") as f:
        written = f.read().decode("utf-8")
    assert written == FINAL_LINE, "written entry differs from the line"


if __name__ == "__main__":
    main()

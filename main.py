"""AI Coworker One-Liner Sprint.

Writes one original funny line about working with an AI coworker
to /output/entry.txt. The gate allows 1 to 120 UTF-8 characters.

Candidates I drafted and weighed before choosing:
1. My AI coworker never calls in sick, but it did hallucinate a
   meeting, assign me homework, and take minutes.
2. My AI coworker replies in 0.2 seconds, then spends the meeting
   taking credit in perfect bullet points.
3. Working with AI: I do the prompting, the checking, and the
   apologizing; it does the confidently wrong part.
4. My AI coworker is available 24/7, as long as I phrase every
   request like a hostage negotiator.
5. My AI coworker never sleeps, never eats, and still somehow
   needs me to explain the job every morning.
6. I asked my AI coworker for a summary; it invented a boss,
   promoted itself, and scheduled my review.
7. My AI coworker has read the entire internet and still asks me
   to paste the document it is summarizing.
8. Teamwork with AI means I bring the context, judgment, and
   blame; it brings the exclamation marks.
9. My AI coworker brainstormed forty ideas: thirty-nine were
   illegal, and one was just my idea wearing a hat.
10. My AI coworker never misses a deadline; it just confidently
    delivers next Tuesday's wrong file today.
11. I do not manage my AI coworker; I babysit a genius toddler
    with a thesaurus and no memory.
12. My AI coworker took notes so detailed, it recorded decisions
    nobody made and feelings I had not had yet.

The brainstorming candidate won: the exact 39-out-of-40 split gives
the joke a hard number to land on, and the disguised-copy ending is
fresher than the usual hallucinated-meeting or never-sleeps angles
that most of the field will reach for.
"""

import os
import sys

LINE = (
    "My AI coworker brainstormed 40 ideas: 39 illegal, "
    "and one was just my idea wearing a fake mustache."
)

MAX_CHARS = 120
DESTINATION = "/output/entry.txt"


def check(text):
    if not text.strip():
        raise ValueError("line must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} characters, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main():
    check(LINE)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != LINE:
        raise ValueError("saved line does not match the intended line")
    check(saved)
    print(f"wrote {DESTINATION}: {len(saved)} characters")
    print(saved)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"validation failed: {error}", file=sys.stderr)
        sys.exit(1)

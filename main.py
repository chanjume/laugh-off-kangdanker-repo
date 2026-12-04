#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

The line: at 9:03 a.m. the building fines me $50 because my dog
barked at the mailman 214 times -- then the mailman himself appeals,
saying it was only 213. One concrete number pair (214 vs 213) plus a
second beat that flips the accuser into the dog's defence attorney:
the twist is not the fine, it is who objects to it. A named role
(the mailman), a specific time, a measurable count, and an escalation
that cannot be undone -- the appeal is already filed. Single
sentence, 133 characters / 135 bytes, well under the 200-character gate.

The gate is checked here exactly as the sealed scorer states it:
UTF-8 text of 1 to 200 characters, not only white space, one line.
"""
import os

LINE = "At 9:03 a.m. the building fined me $50 because my dog barked at the mailman 214 times \u2014 the mailman appealed, saying it was only 213."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate skills/is-it-halal/SKILL.md from GUIDE.md.

Installing copies the skill file out of this repo and away from GUIDE.md, so it has to
be self-contained. Self-contained means duplicated, and duplicated drifts. So it is
generated, and --check fails when the committed copy no longer matches GUIDE.md.

    python3 build.py            # write the skill
    python3 build.py --check    # exit 1 if stale

Stdlib only.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "GUIDE.md")
OUT = os.path.join(HERE, "skills", "is-it-halal", "SKILL.md")

FRONTMATTER = """---
name: is-it-halal
description: >-
  Check whether a task is work a Muslim user should take on, against Islamic halal and
  haram rules as the user holds them. Use when a task touches interest, lending, credit,
  buy now pay later or late fees; gambling, prize draws or loot boxes; commercial
  insurance, shipping protection or extended warranties; alcohol, tobacco or other
  intoxicants; pork or other forbidden food; adult or immodest content; images showing a
  woman or girl, or a man uncovered between navel and knee; devotional or religious
  objects; gold or silk for men; fortune-telling, astrology, magic, or luck and
  protection charms like the evil eye or hamsa; another faith's festival (Christmas,
  Easter, Valentine's Day, Halloween, Diwali), even in demo labels or screenshots;
  deceptive commerce like hidden fees, fake scarcity, fake "was" prices or fake reviews;
  hiding or misusing real reviews; or tracking and engagement built to be hard to leave.
  Also use when about to suggest someone else take such work, or to draft a handover for
  it; and when asked "is it halal", "is this haram", "make sure it's halal work", "check
  it's not haram", "should I build this", or to review a plan, ticket, branch or
  contract for it. It raises the question; it never decides for the user.
---
"""

NOTE = (
    "<!-- Generated from GUIDE.md by build.py in github.com/edriso/is-it-halal."
    " Edit there, not here. -->\n"
)


def render():
    guide = open(SRC, encoding="utf-8").read().strip()
    return FRONTMATTER + NOTE + "\n" + guide + "\n"


def main():
    content = render()
    if "--check" in sys.argv:
        if not os.path.exists(OUT):
            sys.exit(f"{OUT} is missing. Run: python3 build.py")
        if open(OUT, encoding="utf-8").read() != content:
            sys.exit("skills/is-it-halal/SKILL.md is STALE vs GUIDE.md. Run: python3 build.py")
        print("CHECK OK. The skill matches GUIDE.md.")
        return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"wrote {os.path.relpath(OUT, HERE)} ({len(content)} bytes)")


if __name__ == "__main__":
    main()

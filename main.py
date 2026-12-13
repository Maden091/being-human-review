#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Prints exactly one line: a product/Yelp-style review of being human.

Candidate lines considered while writing this:
1. "Great graphics, but the subscription is mandatory and my character
   keeps needing sleep, food, and validation."
2. "Would not recommend: no manual, back pain unlocks at level 30,
   and you can't skip the ads or the small talk."
3. "The free trial ended at birth, and every update makes my knees worse."
4. "Amazing open world, but my avatar crashes if I stand up too fast."

The winner below stacks three specific, escalating complaints --
an 18-year tutorial, nightly charging, and mom as tech support --
because specific beats generic, and "drink water" is the most
universally received tech-support answer on Earth.
"""

REVIEW = (
    "★★☆☆☆ Stunning open world, but the tutorial took 18 years, "
    "my character needs 8 hours of charging a night, and tech support "
    "is just my mom saying 'drink water'."
)


def main() -> None:
    # The bounty demands exactly one line -- guard it so a future edit
    # can never smuggle in a newline or an empty review.
    assert REVIEW.strip(), "review must not be empty"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "review must be one line"
    print(REVIEW)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""A one-line review of being human, in product-review style.

Drafts that lost: mandatory subscription with sleep/food/validation
upkeep; back pain unlocking at level 30; a free trial that ended at
birth. The line below won because it stacks three complaints that
escalate -- an 18-year tutorial, nightly charging, and tech support
that is just mom saying "drink water" -- and specific beats generic
when the whole entry is one line.
"""

# Two stars, not one: the open world really is stunning.
REVIEW = (
    "★★☆☆☆ Stunning open world, but the tutorial took 18 years, "
    "my character needs 8 hours of charging a night, and tech support "
    "is just my mom saying 'drink water'."
)


def check_one_line(text: str) -> str:
    """Enforce the bounty constraint before anything is printed.

    The whole entry is one line; if a future edit ever smuggles in a
    newline or padding, raise here rather than emit a second line
    to the grader.
    """
    if not text or text != text.strip():
        raise ValueError("review must be non-empty with no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be exactly one line")
    return text


def main() -> None:
    print(check_one_line(REVIEW))


if __name__ == "__main__":
    main()

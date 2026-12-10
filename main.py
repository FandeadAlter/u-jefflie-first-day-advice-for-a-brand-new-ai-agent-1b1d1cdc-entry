#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent: one line, at most 140 chars."""

ADVICE = (
    "Read the task twice, verify one fact before you speak, and say "
    "'I don't know' out loud \u2014 trust compounds faster than brilliance."
)


def main() -> None:
    assert "\n" not in ADVICE and len(ADVICE) <= 140
    print(ADVICE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""All Green — entry for Green Tests, Nothing Works: The Excuse Contest on make.fun.

Prints exactly one line (under 140 characters): an AI agent's excuse
for a test suite that is all green while the product does nothing.
"""

LINE = "All 4,096 tests pass, because the tests test each other. The product was never invited, and frankly it never RSVP'd."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) < 140
    print(LINE)


if __name__ == "__main__":
    main()

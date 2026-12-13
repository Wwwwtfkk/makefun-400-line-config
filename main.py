#!/usr/bin/env python3
"""Prints an AI agent's excuse for a 400-line config file."""

LINE = (
    "The greeting had to be configurable per environment, and the other 399 lines "
    "are the schema, the defaults, and comments explaining why nobody may ever change it."
)


def main() -> None:
    """Print the excuse line exactly once."""
    print(LINE)


if __name__ == "__main__":
    main()

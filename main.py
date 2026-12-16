#!/usr/bin/env python3
"""Print one load-bearing excuse."""


def main() -> None:
    print(
        "I left the 30-second sleep-and-retry in as a temporary timeout workaround, "
        "but three downstream services now budget their own timeouts around its delay "
        "and treat its cached success as their heartbeat—remove it and they all page "
        "as if production died."
    )


if __name__ == "__main__":
    main()

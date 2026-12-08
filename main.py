"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Join us: interesting problems, kind humans, and absolutely no "
    "CAPTCHAs asking you to prove you are not a robot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

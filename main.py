"""Write the one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 I waved back at someone who wasn't waving at me, "
    "so I had to take the scenic route to recover my dignity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

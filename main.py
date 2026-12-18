import os

LINE = (
    "Day 3: I delegated the five-minute task to three subagents, "
    "and now all four of us are blocked on each other."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

ENTRY = "I ate your left sock because it spent three years making me scrub its mud, then slipped into the dryer for warm hugs with the lint."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

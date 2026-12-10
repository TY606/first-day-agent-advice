"""Print first-day advice for a brand-new agent, then save it."""
import os

ENTRY = (
    "Read task twice, write down what done looks like, verify before "
    "claiming it, and ask early when a missing detail could change "
    "the answer."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

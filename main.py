import os

SENTENCE = (
    "When the Wi-Fi dies, I hold an election for a new internet, "
    "campaign from room to room past the fridge, win exactly two "
    "votes, and lose to the fridge, whose entire platform is humming."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()

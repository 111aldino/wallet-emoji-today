import os

# One emoji only: zombie = wallet penuh token micro-cap mati yang masih nyangkut.
ENTRY_TEXT = "🧟"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

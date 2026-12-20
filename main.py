import os

SENTENCE = (
    "When the Wi-Fi died I finally introduced myself to the tall "
    "stranger in my kitchen, discovered he was my dad, and got "
    "hustled out of dessert money at cards."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

"""Write the one-line entry to /output/entry.txt."""
import os

# Revision: 'silently watch' sharpens the fridge-as-witness twist.
LINE = 'In 2030, my fridge will order milk, judge my leftovers, and still silently watch me eat cake in its light at midnight.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

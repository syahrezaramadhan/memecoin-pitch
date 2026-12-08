"""One-line memecoin pitch.

Writes the pitch to /output/entry.txt (1-160 characters, UTF-8).
"""

import os

PITCH = "Junkdrawercoin: the only wallet that holds 400 tokens, 3 dead batteries, and a key nobody can identify."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()

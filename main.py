"""Write the alarm clock's one-line excuse to entry.txt."""

import os

TEXT = (
    "I rang at 7, you snoozed me nine times and threw me across the room "
    "— at some point I stopped being your alarm and became your hostage."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

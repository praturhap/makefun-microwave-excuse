"""Writes the one-line microwave excuse entry to entry.txt."""

import os

LINE = "I quit heating at 0:47, but you were smiling at the burrito going around, so I kept spinning it; the only warm thing left in here is your optimism."

def main():
    # Grader-provided output directory (defaults to /output).
    d = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

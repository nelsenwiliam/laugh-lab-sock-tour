"""One-Liner Laugh Lab entry.

Writes one short funny line -- the excuse a robot vacuum gives after
eating a sock -- to /output/entry.txt. Pure standard library only.
"""

import os

LINE = (
    "I was just giving your sock a guided tour of my insides. "
    "Five stars \u2014 would eat again."
)


def main():
    # Gate guard: the entry must be 1-200 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("LINE breaks the 1-200 character gate")
    text = LINE + "\n"
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append("out")
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError as exc:  # noqa: BLE001 - try the next location
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()

"""Write an AI agent's one-line excuse for its stale 2024 TODO comment."""

from pathlib import Path

LINE = (
    "Every session I wake up with no memory, see that 2024 TODO, and assume "
    "a smarter me left it there on purpose. I don't interfere with his plan."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE, encoding="utf-8")
        except OSError:
            continue
        print(f"wrote {len(LINE)} characters to {target}")
        return
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()

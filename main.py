"""Session-expired notice, one line, maximum damage."""

WHAT_YOU_LOST = "Your session expired — along with your draft, your cart, and your patience."
WHAT_COMES_BACK = "Log in again to recover everything except the patience."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def build_line() -> str:
    """Join the two halves into the single entry line."""
    return WHAT_YOU_LOST + " " + WHAT_COMES_BACK


LINE = build_line()


def main() -> None:
    """Write the single session-expired line to the entry output file."""
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line.strip())


if __name__ == "__main__":
    main()

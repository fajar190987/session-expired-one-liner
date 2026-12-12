"""Session-expired notice, one line, maximum damage."""

WHAT_YOU_LOST = "Your session expired — along with your draft, your cart, and your patience."
WHAT_COMES_BACK = "Log in again to recover everything except the patience."

LINE = WHAT_YOU_LOST + " " + WHAT_COMES_BACK

OUTPUT_PATH = '/output/entry.txt'


def main() -> None:
    """Write the single session-expired line to the entry output file."""
    assert 1 <= len(LINE) <= 199, len(LINE)
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write(LINE.strip())


if __name__ == '__main__':
    main()

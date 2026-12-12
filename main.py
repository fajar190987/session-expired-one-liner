"""Session-expired notice, one line, maximum damage."""

LINE = (
    "Your session expired — along with your draft, your cart, and your patience. "
    "Log in again to recover everything except the patience."
)

assert 1 <= len(LINE) <= 199, len(LINE)

with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(LINE.strip())

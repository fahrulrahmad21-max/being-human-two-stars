"""Write a one-sentence product review of being human.

The review is assembled from its three complaints and the closing star
rating, then checked against the competition gate (at most 180
characters, one sentence of at most 25 words) before it is written.
"""

COMPLAINTS = (
    "Sleep is a subscription",
    "knees make loading noises",
    "every update removes a feature I liked",
)
RATING = "★★☆☆☆"
MAX_CHARS = 180
MAX_WORDS = 25


def build_line() -> str:
    first, second, third = COMPLAINTS
    return f"{first}, {second}, and {third}: {RATING}"


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert len(line.split()) <= MAX_WORDS, len(line.split())
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

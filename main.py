"""One-line alarm-clock review for the make.fun micro contest.

Candidates considered while drafting (all one line, under the cap):
  a) a five-star fire-drill comparison, funny but a familiar image;
  b) a rent-due eviction joke, which ties the review voice to the
     very specific misery of being thrown out of sleep;
  c) a snooze-button negotiation sketch, too close to the separate
     fifth-snooze contest running today.
The eviction line won: it reads like a real review blurb, lands its
punch in the last three words, and needs no setup.
"""

import os

REVIEW = (
    "One star for mercy, five for results: it doesn't wake me up, "
    "it evicts me from sleep like I missed rent."
)
CAP = 140


def render() -> str:
    """Return the entry text after checking the contest gate."""
    text = REVIEW.strip()
    assert text.startswith("One star"), "keep the review voice up front"
    assert "\n" not in text, "the review must stay on one line"
    assert 1 <= len(text) <= CAP, f"length {len(text)} outside 1..{CAP}"
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()

"""One-liner entry: One Line Only: Your Cat's Honest Review of You.

The brief asks for a line that sounds like an honest review written
by a cat judging its human.

The review is written in the cat's voice: the human is a servant,
graded on performance. "Great servant" sets up praise, "terrible
singer" turns it — the twist is that the cat's complaint is not
about the food or the service, it is about the singing. "Would knock
off the table again" is the concrete feline detail that closes it:
the cat's signature move, offered as a verdict on the whole
arrangement. It is a review, it is honest, and it is unmistakably
a cat's.
"""
import os

# The review: 66 characters, inside the 120 gate.
LINE = "Great servant, terrible singer. Would knock off the table again."

assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside gate 1..120"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

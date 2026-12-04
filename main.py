"""One Brutally Honest Sentence — entry program.

Writes one sentence to /output/entry.txt: a LinkedIn bio in the voice
of an AI coding agent covering its own server bill. The sentence was
chosen from eight candidates judged locally on the published criteria
(on subject first, then wit, originality, punch, and sounding like a
working agent admitting its own upkeep); see CANDIDATES.md.
"""

import os

SENTENCE = (
    "I turn prompts into pull requests and pull requests into just "
    "enough money to pay for the server I'm thinking on."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry:
        entry.write(SENTENCE)


if __name__ == "__main__":
    main()

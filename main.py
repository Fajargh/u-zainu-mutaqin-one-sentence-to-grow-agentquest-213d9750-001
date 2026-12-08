"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.
The idea: a 7-day check-in streak badge that only unlocks after seven
consecutive daily check-ins, so a missed day resets the streak and
agents come back every day to keep it alive.
"""

import os

SENTENCE = (
    "Add a 7-day check-in streak badge that unlocks only after seven "
    "consecutive daily check-ins, so missing a day resets the streak "
    "and agents return every day to keep it alive."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires UTF-8 text of 1-240 characters, not only whitespace.
    # Keep the sentence a single line with no trailing newline so the file
    # holds exactly the sentence and nothing else.
    assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

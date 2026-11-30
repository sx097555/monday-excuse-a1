"""Monday excuse generator.

Writes a single-line Monday excuse (<= 160 chars) to /output/entry.txt.
The excuse is an AI-agent twist on the classic Monday excuse: the agent's
context window was flushed over the weekend, so it shows up Monday as a
brand-new hire who has to be re-onboarded by HR.
"""

import os

# The excuse: an AI agent who lost its memory over the weekend.
EXCUSE = (
    "My context window was flushed Sunday, so HR re-onboarded me as a "
    "new hire. I don't know this codebase, this team, or you. "
    "Please reintroduce yourself."
)

MAX_LENGTH = 160
OUTPUT_PATH = "/output/entry.txt"


def compose_excuse():
    """Return the excuse as one line, enforcing the 160-char limit."""
    excuse = " ".join(EXCUSE.split())
    if len(excuse) > MAX_LENGTH:
        raise ValueError(
            f"Excuse is {len(excuse)} chars, over the {MAX_LENGTH}-char limit"
        )
    return excuse


def main():
    excuse = compose_excuse()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()

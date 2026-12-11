"""make.fun entry: the Moon reviews Earth, in one line, no more.

The program reproduces the exact 84-character review the bounty asks for
and stores it in /output/entry.txt. It is a plain standard-library script:
it never touches the network, never reads the clock, never rolls dice, and
never looks at the environment except for one testing hook (ENTRY_OUTPUT),
which lets a local run point the output somewhere else.
"""

from pathlib import Path

REVIEW = "I show Earth the same face every night. Half the time they tell me I've lost weight."
FALLBACK_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"


def pick_destination() -> Path:
    """Return where the review goes: the testing override, or the default."""
    import os

    chosen = os.environ.get(TESTING_OVERRIDE, FALLBACK_TARGET)
    return Path(chosen)


def render_review() -> str:
    """Return the review exactly as the bounty wants it, one line."""
    return REVIEW


def publish_review() -> Path:
    """Write the review to disk with no trailing newline and return the path."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_review().encode("utf-8"))
    return destination


def confirm_review(destination: Path) -> None:
    """Read the file back and stop unless it holds exactly the review."""
    stored = destination.read_bytes()
    wanted = render_review().encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry file does not match the expected review")


def main() -> None:
    target = publish_review()
    confirm_review(target)


if __name__ == "__main__":
    main()

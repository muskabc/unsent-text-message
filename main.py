# unsent-text-message: emit a single sentence, the text that never got sent.
# Pure standard library, deterministic, no network access.

from os import environ
from pathlib import Path

DRAFT = (
    "hey, I still put two mugs out at seven every morning and only notice "
    "when the kettle clicks off, and you're still the first person I want "
    "to tell about it."
)


def candidate_dirs():
    override = environ.get("ENTRY_OUTPUT_DIR", "").strip()
    if override:
        yield Path(override)
    yield Path("/output")
    yield Path.cwd() / "output"


def emit(directory):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(DRAFT + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:  # permissions are best-effort; the text is what matters
        return target
    return target


def run():
    failures = []
    for directory in candidate_dirs():
        try:
            emit(directory)
        except OSError as problem:
            failures.append(problem)
        else:
            return 0
    raise failures[-1]


if __name__ == "__main__":
    raise SystemExit(run())

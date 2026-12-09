
from collections import Counter
from pathlib import Path

LEVELS = ("INFO", "WARNING", "ERROR")


def read_log_file(path):
    """Read the log file and return its content."""
    return Path(path).read_text(encoding="utf-8")


def count_log_levels(path):
    """Count INFO, WARNING and ERROR entries in a log file."""

    text = read_log_file(path)

    counts = Counter()

    for line in text.splitlines():
        tokens = set(line.split())

        for level in LEVELS:
            if level in tokens:
                counts[level] += 1

    return {
        level: counts.get(level, 0)
        for level in LEVELS
    }

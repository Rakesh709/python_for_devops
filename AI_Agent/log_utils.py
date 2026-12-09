
from pathlib import Path
from collections import Counter
import re
import subprocess

LEVELS = ("INFO", "WARNING", "ERROR", "CRITICAL")


def read_log_file(path):
    """Read log file content."""

    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    return file_path.read_text(encoding="utf-8")


def count_log_levels(text):
    """Count each log level."""

    counts = Counter()

    for line in text.splitlines():

        for level in LEVELS:

            pattern = rf"\b{level}\b"

            if re.search(pattern, line):
                counts[level] += 1

    return {
        level: counts.get(level, 0)
        for level in LEVELS
    }


def analyze_log_file(path):
    """Read logs and return analysis results."""

    text = read_log_file(path)

    counts = count_log_levels(text)

    issues = []

    for line in text.splitlines():

        if re.search(r"\b(ERROR|CRITICAL)\b", line):
            issues.append(line)

    return {
        "file": path,
        "total_lines": len(text.splitlines()),
        "counts": counts,
        "issues": issues
    }


def show_docker_container():
    return subprocess.run(["docker","ps","-a"],capture_output=True,text=True)

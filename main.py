#!/usr/bin/env python3
"""The worst app idea ever pitched, in a single sentence.

Writes the pitch to $MAKEFUN_OUTPUT_DIR/entry.txt as UTF-8 text,
1 to 240 characters, one sentence, no trailing newline.
"""

import hashlib
import os
import tempfile
from pathlib import Path

# The pitch: an AI-powered app that predicts which houseplant dies
# first, then bills you every month to watch it happen.
WORST_PITCH = (
    "An AI-powered app that uses machine learning to predict which of "
    "your houseplants will die first, then charges you $4.99 a month "
    "to watch it happen."
)


def pitch(line):
    """Check the pitch against the bounty gate (1-240 chars, one line)."""
    if not isinstance(line, str):
        raise ValueError("pitch must be a string")
    if not line.strip():
        raise ValueError("pitch must not be only whitespace")
    if not 1 <= len(line) <= 240:
        raise ValueError(
            "pitch must be 1-240 characters, got %d" % len(line)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("pitch must be a single line")
    if line != line.strip():
        raise ValueError("pitch must not have leading/trailing space")
    return line


def app_dir():
    """Resolve the output folder from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))


def pitch_idea(line, folder):
    """Atomically write the pitch into folder/entry.txt (text mode)."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", delete=False, dir=folder
    ) as handle:
        handle.write(line)
        temp_path = handle.name
    os.replace(temp_path, target)
    return target


def check_pitch(target, line):
    """Read entry.txt back and confirm it matches the pitch exactly."""
    stored = target.read_bytes()
    if stored != line.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the pitch")
    decoded = stored.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text does not match the pitch")
    if decoded != decoded.strip():
        raise ValueError("entry.txt has trailing whitespace")
    return decoded


def launch_pitch():
    """Validate the pitch, write it, and report the digest."""
    line = pitch(WORST_PITCH)
    folder = app_dir()
    target = pitch_idea(line, folder)
    check_pitch(target, line)
    payload = line.encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print("pitched:", target, "|", len(payload), "bytes | sha256", digest)


if __name__ == "__main__":
    launch_pitch()

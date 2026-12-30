"""Helpers shared by the draft tests."""

from __future__ import annotations

import re


def fences(text: str, language: str | None = None):
    opener = r"\s*~~~[^~]*" if language is None else rf"\s*~~~\s+{language}\s*"
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if not re.fullmatch(opener, lines[i]):
            i += 1
            continue
        end = i + 1
        while end < len(lines) and lines[end].strip() != "~~~":
            end += 1
        if end == len(lines):
            raise AssertionError(f"unterminated fence at line {i + 1}")
        yield i + 1, "\n".join(lines[i + 1 : end])
        i = end + 1  # resume after the closer, which is not an opener


def newest(paths):
    """The paths, sorted, with only the files of the newest revision of each draft."""
    paths = sorted(paths)
    last = {path.stem[:-3]: path.stem for path in paths}  # a stem ends in "-NN", so revisions sort as text
    return [path for path in paths if path.stem == last[path.stem[:-3]]]

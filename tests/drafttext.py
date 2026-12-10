"""Helpers shared by the draft tests."""

from __future__ import annotations

import re


def fences(text: str, language: str | None = None):
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        opener = lines[i]
        if language is None and not re.fullmatch(r"\s*~~~(\s+\w+)?\s*", opener):
            i += 1
            continue
        if language is not None and not re.fullmatch(rf"\s*~~~\s+{language}\s*", opener):
            i += 1
            continue
        end = i + 1
        while end < len(lines) and lines[end].strip() != "~~~":
            end += 1
        if end == len(lines):
            raise AssertionError(f"unterminated fence at line {i + 1}")
        yield i + 1, "\n".join(lines[i + 1 : end])
        i = end + 1  # resume after the closer, which is not an opener

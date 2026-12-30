#!/usr/bin/env python3
"""Checks of the helpers that the draft tests share."""

from __future__ import annotations

import unittest
from pathlib import Path

from drafttext import fences, newest


class DraftText(unittest.TestCase):
    def test_a_fence_opens_with_any_info_string(self):
        for info in ("", " json", " ascii-art", " c++", ' json title="x"'):
            with self.subTest(info=info):
                text = f"~~~{info}\nfirst\n~~~\nbetween\n~~~\nsecond\n~~~\n"
                self.assertEqual(list(fences(text)), [(1, "first"), (5, "second")])

    def test_newest_drops_every_file_of_a_replaced_revision(self):
        replaced = ["draft-x-moq-09.md", "draft-x-moq-09.xml"]
        kept = ["draft-x-moq-10.md", "draft-x-moq-fec-01.xml"]
        self.assertEqual([path.name for path in newest(map(Path, kept + replaced))], kept)


if __name__ == "__main__":
    unittest.main()

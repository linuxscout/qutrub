#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
#  test_hamza_waw_jamaa.py
#
#  Regression tests for issue #39: spelling of the middle hamza when it is
#  preceded by an alif and followed by waw al-jamaa (هم / أنتم).
#  The hamza is written on the line: جَاءُوا، سَاءُوا، يَسْتَاءُونَ.
#
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.

import unittest
import sys
sys.path.append('../libqutrub')
import libqutrub.conjugator


class HamzaWawJamaaTestCase(unittest.TestCase):
    """Hamza spelling with waw al-jamaa."""

    def conjugate(self, verb):
        return libqutrub.conjugator.conjugate(
            verb, u"ضمة", True, True, True, False, True, True, False, False,
            "DICT")

    def test_past_waw_jamaa(self):
        """Past tense with هم: the hamza stays on the line."""
        for verb, expected in (
                (u"سَاءَ", u"سَاءُوا"),
                (u"جَاءَ", u"جَاءُوا"),
                (u"شَاءَ", u"شَاءُوا"),
                (u"اِسْتاءَ", u"اِسْتَاءُوا"),
        ):
            table = self.conjugate(verb)
            self.assertEqual(table[u"الماضي المعلوم"][u"هم"], expected,
                             "past هم of %s" % verb)

    def test_present_after_waw(self):
        """Present tense after a waw: the hamza stays on the line too."""
        table = self.conjugate(u"سَاءَ")
        self.assertEqual(table[u"المضارع المعلوم"][u"هم"], u"يَسُوءُونَ")
        self.assertEqual(table[u"المضارع المعلوم"][u"أنتم"], u"تَسُوءُونَ")

    def test_present_waw_jamaa_after_alif(self):
        """Present tense of a verb whose hamza follows an alif."""
        table = self.conjugate(u"اِسْتاءَ")
        self.assertEqual(table[u"المضارع المعلوم"][u"هم"], u"يَسْتَاءُونَ")
        self.assertEqual(table[u"المضارع المعلوم"][u"أنتم"], u"تَسْتَاءُونَ")


if __name__ == '__main__':
    unittest.main()

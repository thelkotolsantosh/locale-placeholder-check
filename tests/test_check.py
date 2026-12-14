import unittest
from check import catalog, compare, fields


class TranslationTests(unittest.TestCase):
    def test_reorder(self):
        self.assertEqual(fields("{a} {b}"), fields("{b} y {a}"))

    def test_escaped(self):
        self.assertFalse(fields("{{literal}}"))

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            catalog('{"x":"a","x":"b"}')

    def test_bad_messages(self):
        for raw in ['[]', '{"a":3}', '{"a":"{"}', '{"a":"{0}"}',
                    '{"a":"{n:{width}}"}', '{"a":"{x.y}"}']:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                catalog(raw)

    def test_keys(self):
        self.assertEqual(list(compare({"a": {}}, {"b": {}})),
                         ["missing key 'a'", "extra key 'b'"])

    def test_repeat(self):
        self.assertEqual(list(compare({"k": fields("{x}{x}")}, {"k": fields("{x}")})),
                         ["'k' missing 'x' x1"])

    def test_format_change(self):
        self.assertEqual(list(compare({"k": fields("{x!r}")}, {"k": fields("{x:.2f}")})),
                         ["'k' missing 'x!r' x1", "'k' extra 'x:.2f' x1"])

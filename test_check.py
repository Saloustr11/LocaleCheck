import unittest
from check import compare


class TestCheck(unittest.TestCase):
    def test_cases(self):
        for a, b, expected in [
            ({"a/b": 1}, {}, ["/a~1b: missing"]),
            ([], [1], ["/0: extra"]),
            ([True], [1], ["/0: wrong type"]),
            (["Hello"], [" "], ["/0: empty"]),
            (["{n}{n}"], ["{n}"], ["/0: placeholders differ"]),
            ("{a} and {b}", "{b} и {a}", []),
        ]:
            with self.subTest(a=a):
                self.assertEqual(list(compare(a, b)), expected)

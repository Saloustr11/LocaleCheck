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


class CommandTest(unittest.TestCase):
    def test_batch(self):
        import io
        import json
        from contextlib import redirect_stdout
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from check import main

        with TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "en.json"
            source.write_text('{"title":"Title"}')
            for data, code in [('{"title":"Titre"}', 0), ('{}', 1),
                               ('{"x":0,"x":1}', 2), ('{', 2)]:
                with self.subTest(data=data):
                    dest = root / "fr.json"
                    dest.write_text(data)
                    with redirect_stdout(io.StringIO()) as output:
                        status = main([str(source), temp, str(dest), "--json"])
                    report = json.loads(output.getvalue())
                    self.assertEqual(status, code)
                    self.assertEqual(report["issues"], int(code == 1))
                    self.assertEqual(len(report["errors"]), int(code == 2))
                    self.assertNotIn(str(source), report["files"])

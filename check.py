"""Compare two JSON translation trees without sending data anywhere."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path


def compare(source, target, path=""):
    if type(source) is not type(target):
        yield f"{path or '/'}: wrong type"
    elif isinstance(source, (dict, list)):
        if isinstance(source, list):
            source, target = dict(enumerate(source)), dict(enumerate(target))
        for key in sorted(source.keys() | target.keys()):
            pointer = path + "/" + str(key).replace("~", "~0").replace("/", "~1")
            if key not in source:
                yield f"{pointer}: extra"
            elif key not in target:
                yield f"{pointer}: missing"
            else:
                yield from compare(source[key], target[key], pointer)
    elif isinstance(source, str):
        if source.strip() and not target.strip():
            yield f"{path}: empty"
        pattern = r"\{[a-zA-Z_][a-zA-Z_0-9]*\}"
        if Counter(re.findall(pattern, source)) != Counter(re.findall(pattern, target)):
            yield f"{path}: placeholders differ"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("translation", type=Path)
    args = parser.parse_args()
    try:
        issues = list(compare(*(json.loads(p.read_text(encoding="utf-8-sig"))
                                for p in (args.source, args.translation))))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    for issue in issues:
        print(issue)
    print(f"Issues: {len(issues)}")
    raise SystemExit(int(bool(issues)))

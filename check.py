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


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"),
                      object_pairs_hook=unique_keys)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("targets", nargs="+", type=Path)
    parser.add_argument("--json", action="store_true", help="machine-readable report")
    args = parser.parse_args(argv)
    errors, results = {}, {}
    try:
        source = read(args.source)
    except (OSError, ValueError) as exc:
        errors[str(args.source)] = str(exc)
    if not errors:
        seen = {args.source.resolve()}
        for target in args.targets:
            paths = sorted(target.glob("*.json")) if target.is_dir() else [target]
            if not paths:
                errors[str(target)] = "no JSON files"
            for path in paths:
                resolved = path.resolve()
                if resolved in seen:
                    continue
                seen.add(resolved)
                try:
                    results[str(path)] = list(compare(source, read(path)))
                except (OSError, ValueError) as exc:
                    errors[str(path)] = str(exc)
        if not results and not errors:
            errors[str(args.source)] = "no translations to compare"
    count = sum(map(len, results.values()))
    if args.json:
        print(json.dumps(dict(files=results, errors=errors, issues=count), indent=2))
    else:
        for path, issues in results.items():
            for issue in issues or ["OK"]:
                print(f"{path}: {issue}")
        for path, error in errors.items():
            print(f"{path}: ERROR: {error}")
        print(f"Files: {len(results)} | Issues: {count} | Errors: {len(errors)}")
    return 2 if errors else int(bool(count))


if __name__ == "__main__":
    raise SystemExit(main())

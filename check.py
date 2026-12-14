"""Check flat JSON translations without formatting any messages."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from string import Formatter


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


def fields(message):
    counts = Counter()
    for _, name, spec, conversion in Formatter().parse(message):
        if name is None:
            continue
        if not name.isidentifier() or conversion not in (None, "s", "r", "a"):
            raise ValueError("expected named fields with optional s/r/a conversion")
        if "{" in spec or "}" in spec:
            raise ValueError("dynamic format specifications are unsupported")
        counts[(name, conversion or "", spec)] += 1
    return counts


def catalog(raw):
    data = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    result = {}
    for key, message in data.items():
        if not isinstance(message, str):
            raise ValueError(f"{key!r} requires a string")
        try:
            result[key] = fields(message)
        except ValueError as exc:
            raise ValueError(f"{key!r} - {exc}") from exc
    return result


def compare(source, target):
    for key in sorted(source.keys() | target.keys()):
        if key not in target:
            yield f"missing key {key!r}"
        elif key not in source:
            yield f"extra key {key!r}"
        elif source[key] != target[key]:
            for label, delta in (("missing", source[key] - target[key]),
                                 ("extra", target[key] - source[key])):
                for (name, conv, spec), count in sorted(delta.items()):
                    token = name + ("!" + conv if conv else "") + (":" + spec if spec else "")
                    yield f"{key!r} {label} {token!r} x{count}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("translation", type=Path)
    args = parser.parse_args(argv)
    catalogs = []
    for path in (args.source, args.translation):
        try:
            catalogs.append(catalog(path.read_text(encoding="utf-8")))
        except (OSError, ValueError, RecursionError) as exc:
            print(f"{path!r} - {exc}", file=sys.stderr)
            return 2
    issues = list(compare(*catalogs))
    print(*issues, f"{len(catalogs[0])} source keys, {len(issues)} issues", sep="\n")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())

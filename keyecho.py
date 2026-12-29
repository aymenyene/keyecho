from pathlib import Path
import argparse
import json
import sys

class Pairs(list):
    pass


def walk(node, pointer=""):
    if isinstance(node, Pairs):
        seen = set()
        for key, value in node:
            child = pointer + "/" + key.replace("~", "~0").replace("/", "~1")
            if key in seen:
                yield "Duplicate key at " + json.dumps(child)
            seen.add(key)
            yield from walk(value, child)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from walk(value, f"{pointer}/{index}")


def check(path):
    return walk(json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=Pairs))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description='Find duplicate keys in JSON objects before a parser silently overwrites a value. Reports JSON Pointer paths, including array indexes. Values are never printed in findings.')
    cli.add_argument("file", type=Path)
    cli.add_argument("--json", action="store_true", help="Print a JSON list")
    args = cli.parse_args()
    try:
        findings = list(check(args.file))
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    if args.json:
        print(json.dumps(findings, ensure_ascii=True))
    else:
        for finding in findings:
            print(finding)
        print(f"{len(findings)} finding(s)")
    sys.exit(int(bool(findings)))

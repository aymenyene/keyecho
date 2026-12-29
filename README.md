# keyecho

[![Tests](https://github.com/aymenyene/keyecho/actions/workflows/tests.yml/badge.svg)](https://github.com/aymenyene/keyecho/actions/workflows/tests.yml)

Find JSON settings that would silently overwrite earlier values. Runs locally with Python 3.10+ and the standard library. No installation or network connection is needed after download.

![keyecho sample runs showing flagged and passing input](preview.svg)

## Quick start

[Download the source](https://github.com/aymenyene/keyecho/archive/refs/heads/main.zip), extract it and open a terminal in the project folder. On Windows you can use `py` instead of `python`.

```sh
python keyecho.py example.txt
python keyecho.py clean.txt
```

The first command deliberately reports findings. The second shows what a passing check looks like. Replace the filename with the path to your own UTF-8 JSON file. The checker leaves your input unchanged.

## Worked example

Input from [example.txt](example.txt)

```text
{"items":[{"id":1,"id":2}]}
```

Terminal output

```text
Duplicate key at "/items/0/id"
1 finding(s)
```

Keep one value per key in an object. Use an array for repeated values. In reported paths, ~1 means slash and ~0 means tilde. Compare the [passing example](clean.txt).

## Scope

Find duplicate keys in JSON objects before a parser silently overwrites a value. Reports JSON Pointer paths, including array indexes. Values are never printed in findings.

## Automation

```sh
python keyecho.py example.txt --json
```

On a valid invocation, standard output contains a JSON array of finding descriptions. Input errors go to standard error.

| Exit | Meaning |
| --- | --- |
| 0 | No findings |
| 1 | Review findings |
| 2 | Check arguments, input path or format |

## Help improve the checker

[Report a problem](https://github.com/aymenyene/keyecho/issues/new) or read the [contribution guide](CONTRIBUTING.md). Use fictional inputs to protect private information.

[MIT license](LICENSE)

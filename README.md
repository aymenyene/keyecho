# keyecho

Find duplicate keys in JSON objects before a parser silently overwrites a value. Reports JSON Pointer paths, including array indexes. Values are never printed in findings.

## Try it locally

Requires Python 3.10 or newer. No downloads, accounts or third-party packages needed.
Run these commands inside the extracted project directory.

```sh
python keyecho.py example.txt
python keyecho.py example.txt --json
python -m unittest -v
```

The example deliberately triggers findings. Replace example.txt with a UTF-8 input file.
The tool reads the file without modifying it. Exit codes are 0 for clean input, 1 for findings and 2 for input errors.
Use the JSON flag to integrate with other tools.

## Contributing

Include a small fictional input, the expected finding and a regression test with a proposed fix.
Avoid including private data in issue reports.

MIT licensed. See LICENSE.

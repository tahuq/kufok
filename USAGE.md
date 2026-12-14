# kufok usage

kufok exists because inline comment on INI and config files kept going wrong in our scripts.

```sh
python -m kufok sample.ini
```

From code:

```python
from main import run

code = run(["--json", "sample.ini"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--apply` | write fixes to a new file |
| `--json` | emit a JSON array of findings |
| `--first N` | check only the first N settings |
| `--stop` | halt after the first failing check |
| `--no-output` | only the exit status matters |

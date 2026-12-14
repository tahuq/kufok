# kufok

kufok exists because inline comment on INI and config files kept going wrong in our scripts.

Inline comment checks for INI and config files (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Quick start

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

## The problem

Edge cases drive this project. Example one: repeated keys either override, append or raise, depending on the library. Example two: there is no INI standard; every parser picks its own comment and escape rules.

## Setup

```sh
pip install git+https://github.com/tahuq/kufok
```

Zero dependencies; requires Python 3.10 or newer.

## Checks

- Line continuation with leading whitespace is a Python configparser feature.
- Keys outside any section are accepted by some parsers and rejected by others.
- Inline comments after a value are part of the value for some parsers.
- Section names may or may not be case-sensitive.

## Command-line options

| Option | Effect |
|---|---|
| `--apply` | write fixes to a new file |
| `--json` | emit a JSON array of findings |
| `--first N` | check only the first N settings |
| `--stop` | halt after the first failing check |
| `--no-output` | only the exit status matters |

## Not supported

No automatic repair of broken settings; they are listed instead.

## Common questions

**Same input, same output?**
Yes, byte for byte.

**CI friendly?**
Yes; exit status plus optional JSON.

**Does it touch the original INI and config files?**
Never. Fixes, if requested, go to a new file.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

Repeated keys either override, append or raise, depending on the library. There is no INI standard; every parser picks its own comment and escape rules. Line continuation with leading whitespace is a Python configparser feature. Keys outside any section are accepted by some parsers and rejected by others. Inline comments after a value are part of the value for some parsers. Section names may or may not be case-sensitive.

## Example run

```
[WARN] kufok setting=1 repeated keys either override, append or raise, depending on
[FIXABLE] kufok setting=2 there is no INI standard; every parser picks its own comment
[FIXABLE] kufok setting=3 line continuation with leading whitespace is a Python config
[WARN] kufok setting=4 keys outside any section are accepted by some parsers and re
[WARN] kufok setting=5 inline comments after a value are part of the value for some
[WARN] kufok setting=6 section names may or may not be case-sensitive
[FIXABLE] kufok setting=7 repeated keys either override, append or raise, depending on
[WARN] kufok setting=8 there is no INI standard; every parser picks its own comment
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Fails closed; options open it up. Results on stdout, errors on stderr.

## Releases

- 0.1.0 published as a GitHub release.

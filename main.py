"""Inline comment checks for INI and config files (python, single file, no dependencies)"""
import sys


NAME = "kufok"


def inline_comment(value):
    quote = None
    for pos, ch in enumerate(value):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch in ";#" and pos > 0 and value[pos - 1] in " \t":
            return pos
    return -1


def scan(items, everything):
    out = []
    for no, text in items:
        stripped = text.strip()
        if "=" not in stripped or stripped.startswith((";", "#", "[")):
            continue
        key, value = stripped.split("=", 1)
        pos = inline_comment(value)
        if pos >= 0:
            out.append((no, "value of %s has an inline comment %r; some parsers keep it as part of the value" % (key.strip(), value[pos:].strip())))
    return out


def read_source(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def parse_items(text):
    return [(no, line) for no, line in enumerate(text.splitlines(), 1) if line.strip()]


def run(args: list[str]) -> int:
    paths = []
    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "-" or not arg.startswith("--"):
            paths.append(arg)
        else:
            print(NAME + ": unsupported option " + arg, file=sys.stderr)
            return 2
        i += 1
    if not paths:
        print("usage: python -m %s [options] FILE..." % NAME, file=sys.stderr)
        return 2
    findings = []
    for path in paths:
        try:
            text = read_source(path)
        except (OSError, UnicodeDecodeError) as exc:
            print("%s: cannot read %s: %s" % (NAME, path, exc), file=sys.stderr)
            return 2
        src = "<stdin>" if path == "-" else path
        everything = parse_items(text)
        items = everything
        findings.extend((src, no, msg) for no, msg in sorted(scan(items, everything)))
    for src, no, msg in findings:
        print(f"{src}: line {no}: {msg}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))

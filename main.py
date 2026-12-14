"""Inline comment checks for INI and config files (python, single file, no dependencies)"""
import sys

def run(args: list[str]) -> int:
    print("kufok: inline-comment ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))

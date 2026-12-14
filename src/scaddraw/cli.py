"""Command line entry point: `scaddraw drawing.py [-D name=value ...]`."""

import argparse
import runpy
import sys
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="scaddraw",
        description="Run a drawing script (a Python file that does `from scaddraw import "
                    "Model, View, Sheet`) so that it can import scaddraw whatever Python "
                    "the script would otherwise use.",
    )
    parser.add_argument("script", type=Path, help="drawing script, e.g. drawing.py")
    parser.add_argument("-D", dest="defines", action="append", default=[], metavar="NAME=VALUE",
                        help="override a top-level variable of the .scad file (repeatable)")
    args = parser.parse_args(argv)
    if not args.script.is_file():
        parser.error(f"no such file: {args.script}")
    for d in args.defines:
        if "=" not in d:
            parser.error(f"-D expects NAME=VALUE, got {d!r}")
    # the script (and Model) read overrides from sys.argv
    sys.argv = [str(args.script)] + [x for d in args.defines for x in ("-D", d)]
    sys.path.insert(0, str(args.script.resolve().parent))
    runpy.run_path(str(args.script), run_name="__main__")


if __name__ == "__main__":
    main()

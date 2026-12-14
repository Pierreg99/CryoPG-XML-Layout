import argparse
import json
import sys
from pathlib import Path
from lxml import etree
from .core import MAX_BYTES, inspect_layout, validate, transform


def read(path):
    with Path(path).open("rb") as file:
        data = file.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("File exceeds size limit")
    return data


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cryo-xml")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("inspect", "validate", "transform"):
        command = sub.add_parser(name)
        command.add_argument("xml")
        if name == "validate":
            command.add_argument("schema", help="Trusted standalone XSD")
        if name == "transform":
            command.add_argument("stylesheet", help="Trusted local XSLT")
    args = parser.parse_args(argv)
    try:
        data = read(args.xml)
        if args.command == "inspect":
            print(json.dumps(inspect_layout(data), ensure_ascii=False, indent=2))
        elif args.command == "validate":
            validate(data, read(args.schema))
            print("Valid")
        else:
            sys.stdout.buffer.write(transform(data, read(args.stylesheet)))
        return 0
    except (OSError, ValueError, etree.LxmlError) as error:
        print(f"XML error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

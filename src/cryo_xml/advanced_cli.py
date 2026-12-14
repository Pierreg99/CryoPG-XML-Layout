import argparse
import json
import sys
from lxml import etree
from .cli import read
from .standards import xpath, sax_events, relaxng, schematron
from .safe_svg import sanitize_svg
from .mapping import map_generic
from .ai import generate_layout, LocalTemplateProvider


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cryo-xml-tools")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("xpath", "sax", "rng", "sch", "safe-svg", "map", "generate-local"):
        command = sub.add_parser(name)
        command.add_argument("input", help="XML file, or prompt for generate-local")
        if name == "xpath":
            command.add_argument("expression")
        if name in ("rng", "sch", "generate-local"):
            command.add_argument("schema")
        if name == "generate-local":
            command.add_argument("--consent", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.command == "generate-local":
            sys.stdout.buffer.write(generate_layout(args.input, LocalTemplateProvider(), read(args.schema), consent=args.consent))
            return 0
        data = read(args.input)
        if args.command == "xpath":
            print(json.dumps(xpath(data, args.expression), ensure_ascii=False))
        elif args.command == "sax":
            print(json.dumps(sax_events(data), ensure_ascii=False))
        elif args.command == "rng":
            relaxng(data, read(args.schema))
            print("Valid")
        elif args.command == "sch":
            valid = schematron(data, read(args.schema))
            print("Valid" if valid else "Invalid")
            return 0 if valid else 1
        elif args.command == "safe-svg":
            sys.stdout.buffer.write(sanitize_svg(data))
        else:
            print(json.dumps(map_generic(data), ensure_ascii=False))
        return 0
    except (OSError, ValueError, etree.LxmlError) as error:
        print(f"XML error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Command line: ``adres "Caferağa Mah. Moda Cad. No:12 Kadıköy/İstanbul"``."""

from __future__ import annotations

import argparse
import csv
import json
import sys

from . import __version__
from .address import Address, parse

_FIELDS = [f for f in Address().to_dict() if f != "warnings"]


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="adres",
        description="Split Turkish addresses into their parts. Reads standard input "
        "(one address per line) when no address is given.",
    )
    p.add_argument("address", nargs="*", help="address text (quote it)")
    out = p.add_mutually_exclusive_group()
    out.add_argument("--line", action="store_true", help="print the cleaned one-line address")
    out.add_argument("--csv", action="store_true", help="print CSV with one column per part")
    p.add_argument("--version", action="version", version=f"adres {__version__}")
    return p


def _read_stdin() -> str:
    """Standard input as text: UTF-8, UTF-16 or the cp1254 of Turkish Windows programs."""
    if not hasattr(sys.stdin, "buffer"):
        return sys.stdin.read()
    data = sys.stdin.buffer.read()
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16", errors="replace")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1254", errors="replace")


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    if args.address:
        lines = [" ".join(args.address)]
    elif sys.stdin.isatty():
        _build_parser().print_usage(sys.stderr)
        return 2
    else:
        lines = [line for line in _read_stdin().splitlines() if line.strip()]

    results = [parse(line) for line in lines]
    if args.csv:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(["input", *_FIELDS])
        for line, a in zip(lines, results, strict=True):
            d = a.to_dict()
            writer.writerow([line, *("" if d[f] is None else d[f] for f in _FIELDS)])
    elif args.line:
        for a in results:
            print(a.format())
    elif len(results) == 1 and args.address:
        print(json.dumps(results[0].to_dict(), ensure_ascii=False, indent=2))
    else:
        for a in results:
            print(json.dumps(a.to_dict(), ensure_ascii=False))
    return 0

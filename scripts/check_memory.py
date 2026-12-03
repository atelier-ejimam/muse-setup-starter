#!/usr/bin/env python3
"""Report capacity metrics for a private UTF-8 Markdown memory file."""

import argparse
from pathlib import Path
import re
import sys


HEADING = re.compile(rb" {0,3}#{1,6}(?:[ \t\r\n]|$)")
FENCE = re.compile(rb" {0,3}(`{3,}|~{3,})([^\r\n]*)")
UTF8_BOM = b"\xef\xbb\xbf"


class PrivateArgumentParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        self.exit(2, "error: invalid arguments; use --help for usage\n")


def positive_bytes(value: str) -> int:
    size = int(value)
    if size <= 0:
        raise argparse.ArgumentTypeError("expected a positive byte count")
    return size


def measure_sections(data: bytes) -> tuple[int, list[int]]:
    """Count lines and group bytes at ATX headings outside fenced code."""
    line_count = 0
    section_sizes = []
    section_size = 0
    open_fence = b""
    for line_count, raw_line in enumerate(data.splitlines(keepends=True), start=1):
        line = raw_line.removeprefix(UTF8_BOM) if line_count == 1 else raw_line
        fence = FENCE.match(line)
        if open_fence:
            if fence:
                marker, suffix = fence.groups()
                if marker.startswith(open_fence) and not suffix.strip(b" \t"):
                    open_fence = b""
        elif fence:
            marker, suffix = fence.groups()
            if marker.startswith(b"~") or b"`" not in suffix:
                open_fence = marker
        elif HEADING.match(line) and section_size:
            section_sizes.append(section_size)
            section_size = 0
        section_size += len(raw_line)
    if section_size:
        section_sizes.append(section_size)
    return line_count, section_sizes


def main(argv: list[str] | None = None) -> int:
    parser = PrivateArgumentParser(
        prog="check_memory.py",
        description="Count UTF-8 bytes, lines and anonymous Markdown sections.",
        allow_abbrev=False,
    )
    parser.add_argument("file", metavar="FILE")
    parser.add_argument("--soft-bytes", type=positive_bytes, default=20480)
    parser.add_argument("--hard-bytes", type=positive_bytes, default=25600)
    args = parser.parse_args(argv)
    if args.soft_bytes > args.hard_bytes:
        parser.error("soft threshold exceeds hard threshold")

    try:
        path = Path(args.file)
        if not path.is_file():
            print("error: could not read a regular file", file=sys.stderr)
            return 2
        data = path.read_bytes()
        data.decode("utf-8")
    except UnicodeDecodeError:
        print("error: input is not valid UTF-8", file=sys.stderr)
        return 2
    except (OSError, ValueError):
        print("error: could not read a regular file", file=sys.stderr)
        return 2

    size = len(data)
    line_count, section_sizes = measure_sections(data)
    if size >= args.hard_bytes:
        status = "hard-limit"
    elif size >= args.soft_bytes:
        status = "soft-warning"
    else:
        status = "normal"

    print(f"status={status}")
    print(f"bytes={size} lines={line_count} sections={len(section_sizes)}")
    for number, section_size in enumerate(section_sizes, start=1):
        print(f"section={number} bytes={section_size}")
    return int(status == "hard-limit")


if __name__ == "__main__":
    sys.exit(main())

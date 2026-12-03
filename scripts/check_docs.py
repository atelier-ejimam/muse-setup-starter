#!/usr/bin/env python3
"""Check local Markdown links, skill metadata, and common publication mistakes."""

import argparse
from pathlib import Path
import re
import subprocess
import sys
from collections.abc import Iterator
from urllib.parse import unquote, urlsplit


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
DESTINATION = r"""<(?P<angled>[^<>\n]+)>|(?P<plain>(?:\\[^\s]|[^\s\\()]|\([^\s()]*\))+)"""
INLINE_LINK = re.compile(
    rf"""(?<!\\)\]\(\s*(?:{DESTINATION})(?=[\s)])"""
)
REFERENCE_LINK = re.compile(
    rf"""^ {{0,3}}\[[^\]]+\]:\s*(?:{DESTINATION})(?=\s|$)"""
)
MARKDOWN_ESCAPE = re.compile(r"\\([!-/:-@\[-`{-~])")
SKILL_FIELD = re.compile(r"^(name|description):[ \t]*(.*)$")
WINDOWS_DEVICE = re.compile(r"(?i)(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?")
WINDOWS_DRIVE = re.compile(r"^[A-Za-z]:[/\\]")
SECRET_FILE = re.compile(
    r"(?i)(?:"
    r"\.env(?:\..+)?|\.envrc|\.netrc|_netrc|\.npmrc|\.pypirc|"
    r"id_(?:rsa|dsa|ecdsa(?:_sk)?|ed25519(?:_sk)?)|"
    r"(?:ssh[_-]?private|private[_-]?key)(?:\..+)?|"
    r"(?:cookies?|credentials|secrets|service[_-]account|token)"
    r"(?:[._-][^.]+)?(?:\.(?:json|ya?ml|txt|ini|toml|db|sqlite3?))?|"
    r".+\.(?:key|p12|pfx|ppk)"
    r")"
)
SECRET_MARKERS = (
    re.compile(rb"(?m)^[ \t]*-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----[ \t\r]*$"),
    re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})\b"),
    re.compile(rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    re.compile(rb"\bxox[baprs]-[0-9]+-[A-Za-z0-9-]{12,}\b"),
    re.compile(rb"\bsk-(?:proj-|ant-api[0-9]+-)?[A-Za-z0-9_-]{32,}\b"),
)


def git_files(root: Path) -> list[str]:
    """Include tracked files and new, non-ignored files before they are staged."""
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        check=True,
        capture_output=True,
    )
    return sorted(set(result.stdout.decode("utf-8", errors="surrogateescape").split("\0")) - {""})


def filename_issue(relative_path: str) -> str | None:
    for name in relative_path.split("/"):
        if (
            name in {"", ".", ".."}
            or name[-1:] in {" ", "."}
            or WINDOWS_DEVICE.fullmatch(name)
            or any(ord(char) < 32 or 127 <= ord(char) <= 159 for char in name)
            or any(char in '\\:*?"<>|' or 0xD800 <= ord(char) <= 0xDFFF for char in name)
        ):
            return "unsafe filename"
        if not name.lower().endswith((".example", ".sample", ".template")) and SECRET_FILE.fullmatch(name):
            return "credential filename"
    return None


def markdown_destinations(markdown: str) -> Iterator[tuple[int, str]]:
    fence = None
    for line_number, line in enumerate(markdown.splitlines(), 1):
        marker = FENCE.match(line)
        if fence is not None:
            if (
                marker
                and marker[1][0] == fence[0]
                and len(marker[1]) >= len(fence)
                and not marker[2].strip()
            ):
                fence = None
            continue
        if marker and (marker[1][0] != "`" or "`" not in marker[2]):
            fence = marker[1]
            continue
        line = INLINE_CODE.sub("", line)
        reference = REFERENCE_LINK.match(line)
        matches = (reference,) if reference else INLINE_LINK.finditer(line)
        for match in matches:
            yield line_number, match["angled"] or match["plain"]


def link_issue(root: Path, source: Path, destination: str) -> str | None:
    destination = MARKDOWN_ESCAPE.sub(r"\1", destination)
    if WINDOWS_DRIVE.match(destination):
        return "invalid or absolute file link"
    try:
        url = urlsplit(destination)
    except ValueError:
        return "invalid link destination"
    if url.scheme == "file":
        return "file URL is outside the repository"
    if url.scheme or url.netloc or not url.path:
        return None

    path = unquote(url.path)
    if path.startswith(("/", "\\")) or "\\" in path or "\0" in path:
        return "invalid or absolute file link"
    try:
        target = (source.parent / path).resolve()
        if not target.is_relative_to(root):
            return "file link escapes the repository"
        if not target.exists():
            return "file link target does not exist"
    except (OSError, RuntimeError, ValueError):
        return "file link target cannot be resolved"
    return None


def skill_fields(markdown: str) -> dict[str, str]:
    """Read the two scalar fields used by starter skills without a YAML dependency."""
    lines = markdown.splitlines()
    fields: dict[str, str] = {}
    if not lines or lines[0] != "---":
        return fields
    try:
        end = lines.index("---", 1)
    except ValueError:
        return fields
    for index in range(1, end):
        match = SKILL_FIELD.match(lines[index])
        if not match:
            continue
        key, value = match.groups()
        value = value.strip()
        if re.fullmatch(r"[|>](?:[+-][1-9]?|[1-9][+-]?)?(?:\s+#.*)?", value):
            continuation = []
            for line in lines[index + 1 : end]:
                if line and not line[0].isspace():
                    break
                continuation.append(line.strip())
            value = " ".join(continuation).strip()
        elif value.startswith(("'", '"')):
            _, _, remainder = value.partition(value[0])
            quoted, closing, _ = remainder.partition(value[0])
            value = quoted.strip() if closing else ""
        else:
            value = re.split(r"[ \t]+#", value, maxsplit=1)[0].strip()
        if value and value.lower() not in {"null", "~"} and not value.startswith("#"):
            fields[key] = value
    return fields


def check_repository(root: Path) -> list[str]:
    root = root.resolve()
    issues: list[str] = []
    for relative in git_files(root):
        issue = filename_issue(relative)
        if issue:
            issues.append(f"{relative!r}: {issue}")
            continue
        source = root / relative
        try:
            if not source.resolve().is_relative_to(root):
                issues.append(f"{relative!r}: file escapes the repository")
                continue
            if not source.is_file():
                continue
            data = source.read_bytes()
        except (OSError, RuntimeError):
            issues.append(f"{relative!r}: file cannot be read")
            continue

        for pattern in SECRET_MARKERS:
            for match in pattern.finditer(data):
                line_number = data.count(b"\n", 0, match.start()) + 1
                issues.append(f"{relative!r}:{line_number}: possible credential in file")

        if source.suffix.lower() != ".md":
            continue
        try:
            markdown = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            issues.append(f"{relative!r}: Markdown must be UTF-8")
            continue
        if source.name == "SKILL.md" and source.parent.parent == root / "skills":
            fields = skill_fields(markdown)
            for key in ("name", "description"):
                if key not in fields:
                    issues.append(f"{relative!r}: missing {key} in skill frontmatter")
            if "name" in fields and fields["name"] != source.parent.name:
                issues.append(f"{relative!r}: skill name must match its directory")
        for line_number, destination in markdown_destinations(markdown):
            issue = link_issue(root, source, destination)
            if issue:
                issues.append(f"{relative!r}:{line_number}: {issue}")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        issues = check_repository(args.root)
    except (OSError, subprocess.CalledProcessError):
        print("Unable to list files in the Git repository.", file=sys.stderr)
        return 1
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print("Documentation checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

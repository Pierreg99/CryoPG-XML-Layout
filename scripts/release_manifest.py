"""Generate or verify a release-candidate artifact checksum manifest; no publishing."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else _legacy(stream)


def _legacy(stream):
    h = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(chunk)
    return h.hexdigest()


def manifest(directory, revision):
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("Expected full Git commit SHA")
    paths = sorted(p for p in directory.iterdir() if p.is_file() and (p.name.endswith(".whl") or p.name.endswith(".tar.gz")))
    if not any(p.name.endswith(".whl") for p in paths) or not any(p.name.endswith(".tar.gz") for p in paths):
        raise ValueError("Wheel and sdist required")
    if any(p.is_symlink() for p in paths):
        raise ValueError("Symlink artifact forbidden")
    return {"revision": revision, "algorithm": "sha256", "artifacts": [
        {"name": p.name, "bytes": p.stat().st_size, "sha256": digest(p)} for p in paths]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("revision")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    path = args.directory / "manifest.json"
    try:
        expected = manifest(args.directory, args.revision)
        if args.verify:
            if json.loads(path.read_text(encoding="utf-8")) != expected:
                raise ValueError("Artifact manifest mismatch")
            print("Manifest verified")
        else:
            path.write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate manifest.json against the files in entries/, with no dependency beyond
the standard library. This is the check a non-Rust consumer can run to trust the
corpus; it does not decode XDR (that needs stellar-xdr), only the data contract:
hashes match, ids are unique, every entry says why it exists.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SCHEMA_VERSIONS = {1}


def fail(messages):
    for m in messages:
        print(f"FAIL: {m}")
    sys.exit(1)


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text())
    problems = []

    schema = manifest.get("schema")
    if schema not in SCHEMA_VERSIONS:
        supported = ", ".join(str(v) for v in sorted(SCHEMA_VERSIONS))
        problems.append(f"unsupported schema {schema!r}, this validator knows {{{supported}}}")

    seen_ids = set()
    for entry in manifest.get("entries", []):
        eid = entry.get("id", "<missing id>")
        if eid in seen_ids:
            problems.append(f"{eid}: duplicate id")
        seen_ids.add(eid)

        path = ROOT / entry["file"]
        if not path.is_file():
            problems.append(f"{eid}: {entry['file']} does not exist")
            continue

        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != entry.get("sha256"):
            problems.append(f"{eid}: sha256 in manifest does not match {entry['file']}")

        if not entry.get("sightings") and not entry.get("cap"):
            problems.append(f"{eid}: names neither a CAP nor a sighting")

        if not entry.get("checks"):
            problems.append(f"{eid}: declares no checks")

    if problems:
        fail(problems)
    print(f"ok: {len(manifest.get('entries', []))} entries, all hashes and ids check out")


if __name__ == "__main__":
    main()

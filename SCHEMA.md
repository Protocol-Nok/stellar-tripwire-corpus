# Manifest schema (version 1)

`manifest.json`:

```jsonc
{
  "schema": 1,
  "xdr_crate": "stellar-xdr 30.0.0 (xdr <git rev>)",
  "entries": [
    {
      "id": "scval-map-key-collision",      // stable id; also the file stem under entries/
      "title": "human-readable summary",
      "cap": "CAP-0040",                     // or null when the shape predates/spans CAPs
      "xdr_type": "ScVal",                   // the XDR type the file decodes as
      "file": "entries/scval-map-key-collision.xdr",
      "sha256": "<lowercase hex, of the file's bytes>",
      "source": {
        "kind": "synthetic",                 // or "captured"
        "detail": "why this shape matters, or which ledger it was captured from"
      },
      "sightings": [                         // issues/PRs where this shape broke something; may be empty only if `cap` is set
        "https://github.com/stellar/js-stellar-sdk/issues/1789"
      ],
      "checks": [ /* see check-kinds.md in stellar-tripwire's docs/checks.md */ ]
    }
  ]
}
```

Every entry names either a `cap` or at least one sighting — an entry that names
neither is rejected by `stellar-tripwire`'s verifier, and by `validate.py` here.

Breaking changes to this shape bump `schema`. Consumers should check it before
reading, not assume version 1 forever.

## Schema bumps and `validate.py`

`validate.py` declares `SCHEMA_VERSIONS`, the set of root schema versions it can
check (currently `{1}`), and rejects any other `schema` with an error naming both
the found version and the supported set. When stellar-tripwire ships a breaking
shape change:

1. Bump `schema` in the generated `manifest.json` and republish the snapshot
   here, without hand-editing `manifest.json` or `entries/` (see `CONTRIBUTING.md`).
2. Add the new version to `SCHEMA_VERSIONS` in `validate.py` and update this
   document's version heading.
3. If the shape actually changed, add a version-dispatch branch in `validate.py`
   keyed on `schema`, checking each version against its own shape, and keep the
   older branches while their versions remain in `SCHEMA_VERSIONS`.

Old snapshots are expected to keep re-validating against a newer validator as
long as their schema version remains in `SCHEMA_VERSIONS`. If a version is
retired from that set, snapshots on that version are pinned to the validator
committed alongside them in git history, not expected to pass HEAD's validator.
The unsupported-schema error path is exercised by `tests/test_validate.py`.

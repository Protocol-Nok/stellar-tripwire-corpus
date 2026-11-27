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

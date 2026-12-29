# Replay manifest schema (version 1)

The replay corpus is a different kind of thing from the root corpus: each entry
here is a whole, synthetic-but-structurally-valid `LedgerCloseMeta`, not a single
decoded value, and what an indexer adapter must report is a set of *observations*
("facts this ledger should produce"), not per-value *checks*. See
[stellar-tripwire's replay protocol](https://github.com/Protocol-Nok/stellar-tripwire/blob/main/docs/replay-protocol.md)
for how an adapter speaks to this corpus.

`replay/manifest.json`:

```jsonc
{
  "schema": 1,
  "xdr_crate": "stellar-xdr 30.0.0 (xdr <git rev>)",
  "entries": [
    {
      "id": "cap73-sac-trust-ledger",
      "title": "human-readable summary",
      "cap": "CAP-0073",                     // or null when the shape predates/spans CAPs
      "file": "replay/entries/cap73-sac-trust-ledger.xdr",  // the whole LedgerCloseMeta
      "sha256": "<lowercase hex, of the file's bytes>",
      "source": {
        "kind": "synthetic",                 // or "real_tx_synthetic_ledger"
        "detail": "what's real and what's synthetic about this ledger, stated explicitly"
      },
      "sightings": [
        "https://github.com/stellar/wallet-backend/issues/731"
      ],
      "observations": [                      // facts a correct indexer must report seeing
        { "kind": "trustline_created", "account_id": "G...", "asset": "USD:G..." }
      ]
    }
  ]
}
```

Every entry names either a `cap` or at least one sighting, and declares at least
one observation — an entry that doesn't is rejected by `stellar-tripwire`'s own
verifier, and by `replay/validate.py` here.

Breaking changes to this shape bump `schema`, independently of the root
`manifest.json`'s own `schema` field — the two corpora can version separately.

## Schema bumps and `replay/validate.py`

`replay/validate.py` declares `SCHEMA_VERSIONS`, the set of replay schema
versions it can check (currently `{1}`), and rejects any other `schema` with an
error naming both the found version and the supported set. When stellar-tripwire
ships a breaking shape change to the replay manifest:

1. Bump `schema` in the generated `replay/manifest.json` and republish the
   snapshot here, without hand-editing `replay/manifest.json` or
   `replay/entries/` (see `CONTRIBUTING.md`).
2. Add the new version to `SCHEMA_VERSIONS` in `replay/validate.py` and update
   this document's version heading.
3. If the shape actually changed, add a version-dispatch branch in
   `replay/validate.py` keyed on `schema`, checking each version against its own
   shape, and keep the older branches while their versions remain in
   `SCHEMA_VERSIONS`.

Old snapshots are expected to keep re-validating against a newer validator as
long as their schema version remains in `SCHEMA_VERSIONS`. If a version is
retired from that set, snapshots on that version are pinned to the validator
committed alongside them in git history, not expected to pass HEAD's validator.
The unsupported-schema error path is exercised by `tests/test_validate.py`.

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

# stellar-tripwire-corpus

[![CI](https://github.com/Protocol-Nok/stellar-tripwire-corpus/actions/workflows/ci.yml/badge.svg)](https://github.com/Protocol-Nok/stellar-tripwire-corpus/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**The published, versioned Stellar ledger conformance corpus — consumable without a Rust toolchain.**

This is the data half of [stellar-tripwire](https://github.com/Protocol-Nok/stellar-tripwire),
which generates it. There are two corpora here, published together but
conceptually distinct:

- **The root corpus** (`manifest.json`, `entries/`): single decoded values and
  the checks an SDK must satisfy to handle them correctly.
- **The replay corpus** (`replay/manifest.json`, `replay/entries/`): whole,
  synthetic-but-structurally-valid ledgers (`LedgerCloseMeta`), and the facts
  ("observations") an indexer must report after processing one. See
  [stellar-tripwire's replay protocol](https://github.com/Protocol-Nok/stellar-tripwire/blob/main/docs/replay-protocol.md)
  for why this is a different kind of check from the root corpus's, not a
  bigger version of the same thing.

See [SOURCE.md](SOURCE.md) for exactly which tag produced this snapshot,
[SCHEMA.md](SCHEMA.md) for the root manifest format, and
[replay/SCHEMA.md](replay/SCHEMA.md) for the replay one.

## Use it from any language

```
manifest.json          # root corpus: entries, their checks, and expected values
entries/*.xdr          # the raw decoded-value bytes
replay/manifest.json   # replay corpus: entries and their expected observations
replay/entries/*.xdr   # the raw whole-ledger (LedgerCloseMeta) bytes
```

Read the relevant `manifest.json`, decode each entry's file with your own
implementation, and compare against what it declares (`checks` for the root
corpus, `observations` for the replay one). No Rust, no network calls, no
stellar-tripwire binary required — that's the point of publishing this
separately.

To run the full comparison (decode, re-encode, check every assertion) instead
of hand-rolling it, use the [`tripwire` CLI](https://github.com/Protocol-Nok/stellar-tripwire)
or the [GitHub Action](https://github.com/Protocol-Nok/stellar-tripwire-action):

```sh
tripwire run . -- <your-sdk-adapter>
tripwire replay run replay -- <your-indexer-adapter>
```

## Validate the corpus itself

```sh
python3 validate.py           # the root corpus
python3 replay/validate.py    # the replay corpus
```

Checks every file's hash against its manifest and that every entry names
either a CAP or a public sighting. Neither decodes XDR — that assertion
lives in `stellar-tripwire`'s own verifier, which CI runs here too (see
below).

## What's in it today

| Entry | Source | Sighting |
|---|---|---|
| `scval-map-key-collision` | synthetic | [js-stellar-sdk#1789](https://github.com/stellar/js-stellar-sdk/issues/1789) |
| `muxed-ids-boundary` | synthetic | [js-stellar-sdk#1785](https://github.com/stellar/js-stellar-sdk/issues/1785), [wallet-backend#716](https://github.com/stellar/wallet-backend/issues/716) |
| `lp-asset-issuer-order` | synthetic | [js-stellar-sdk#1766](https://github.com/stellar/js-stellar-sdk/issues/1766) |
| `set-options-signed-payload-signer` | synthetic | [wallet-backend#729](https://github.com/stellar/wallet-backend/issues/729), [wallet-backend#716](https://github.com/stellar/wallet-backend/issues/716) |
| `captured-testnet-signed-payload-signer` | **captured** — a real transaction, testnet ledger 4437357 | [wallet-backend#716](https://github.com/stellar/wallet-backend/issues/716), [wallet-backend#729](https://github.com/stellar/wallet-backend/issues/729) |

Synthetic entries are built from the official `stellar-xdr` types, not captured
from a live ledger; see [stellar-tripwire's ADR 0002](https://github.com/Protocol-Nok/stellar-tripwire/blob/main/docs/adr/0002-synthetic-before-captured.md).
The captured entry is checked in verbatim from a real network response; see
[ADR 0003](https://github.com/Protocol-Nok/stellar-tripwire/blob/main/docs/adr/0003-captured-entry-provenance.md)
for exactly how and where it was fetched.

### Replay corpus (`replay/`)

| Entry | Source | CAP | Sighting |
|---|---|---|---|
| `captured-signed-payload-signer-ledger` | a real captured transaction (same one `captured-testnet-signed-payload-signer` carries), inside a synthetic ledger | CAP-0040 | [wallet-backend#716](https://github.com/stellar/wallet-backend/issues/716), [#729](https://github.com/stellar/wallet-backend/issues/729) |
| `cap73-sac-trust-ledger` | wholly synthetic | CAP-0073 | [wallet-backend#731](https://github.com/stellar/wallet-backend/issues/731) |

## Updating this corpus

Entries are authored in [stellar-tripwire](https://github.com/Protocol-Nok/stellar-tripwire),
not here. To publish a new snapshot: tag a release there, then open a PR here that
regenerates from that tag (`SOURCE.md` has the exact command) and updates `SOURCE.md`
to point at it. CI fails if the committed files and the regenerated output differ.

## License

Apache-2.0.

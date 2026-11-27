# stellar-tripwire-corpus

[![CI](https://github.com/Protocol-Nok/stellar-tripwire-corpus/actions/workflows/ci.yml/badge.svg)](https://github.com/Protocol-Nok/stellar-tripwire-corpus/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**The published, versioned Stellar ledger conformance corpus — consumable without a Rust toolchain.**

This is the data half of [stellar-tripwire](https://github.com/Protocol-Nok/stellar-tripwire),
which generates it. Each entry is raw XDR bytes for a rare but valid ledger shape,
plus the checks an SDK or indexer must satisfy to handle it correctly. See
[SOURCE.md](SOURCE.md) for exactly which commit produced this snapshot, and
[SCHEMA.md](SCHEMA.md) for the manifest format.

## Use it from any language

```
manifest.json      # entries, their checks, and expected values
entries/*.xdr       # the raw bytes
```

Read `manifest.json`, decode each `entries/<id>.xdr` with your own implementation,
and compare against that entry's `checks`. No Rust, no network calls, no stellar-tripwire
binary required — that's the point of publishing this separately.

To run the full comparison (decode, re-encode, check every assertion) instead of
hand-rolling it, use the [`tripwire` CLI](https://github.com/Protocol-Nok/stellar-tripwire)
or the [GitHub Action](https://github.com/Protocol-Nok/stellar-tripwire-action):

```sh
tripwire run . --adapter <your-adapter>
```

## Validate the corpus itself

```sh
python3 validate.py
```

Checks every file's hash against the manifest and that every entry names either a
CAP or a public sighting. It does not decode XDR — that assertion lives in
`stellar-tripwire`'s own verifier, which CI runs here too (see below).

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

## Updating this corpus

Entries are authored in [stellar-tripwire](https://github.com/Protocol-Nok/stellar-tripwire),
not here. To publish a new snapshot: tag a release there, then open a PR here that
regenerates from that tag (`SOURCE.md` has the exact command) and updates `SOURCE.md`
to point at it. CI fails if the committed files and the regenerated output differ.

## License

Apache-2.0.

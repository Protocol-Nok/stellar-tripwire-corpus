# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This repo
doesn't cut its own version tags — it tracks the upstream tool's releases, so each
regeneration is logged here under `[Unreleased]`, newest first.

## [Unreleased]

### Changed
- Regenerated from stellar-tripwire
  [v0.2.0](https://github.com/Protocol-Nok/stellar-tripwire/releases/tag/v0.2.0):
  root corpus 6 entries, up from 5 (adds `soroban-auth-nested-address-credentials`,
  CAP-0046-11, the first entry to populate a `SorobanAuthorizationEntry`); replay
  corpus 4 entries, up from 2 (adds `cap67-classic-payment-transfer-event-ledger`
  and `captured-pubnet-claimed-sponsored-balance-ledger`, the latter wrapping a
  real pubnet transaction for wallet-backend#677). `xdr_crate` and every
  previously-published entry in both corpora are byte-identical to the `v0.1.6`
  snapshot.
  Also fixes `.github/workflows/ci.yml` and `SOURCE.md`'s regeneration commands,
  which still passed `-p tripwire` for both the root and replay `generate`
  calls — stellar-tripwire's CLI package was renamed to `stellar-tripwire`
  before `v0.1.6` was cut, so this would have broken on this bump regardless of
  which entries changed. Closes #2.

### Added
- The replay corpus (`replay/manifest.json`, `replay/entries/`), published
  here for the first time: 2 entries for stellar-tripwire's indexer replay
  harness, a different kind of check from the root corpus's (whole ledgers
  and the facts an indexer must report from them, not single decoded
  values). See `replay/SCHEMA.md` and
  [stellar-tripwire's replay protocol](https://github.com/Protocol-Nok/stellar-tripwire/blob/main/docs/replay-protocol.md).
  Validated the same way as the root corpus, with its own `replay/validate.py`.

### Changed
- Regenerated from stellar-tripwire
  [v0.1.6](https://github.com/Protocol-Nok/stellar-tripwire/releases/tag/v0.1.6).
  The root corpus is unchanged (still the same 5 entries) — this bump is
  about the new replay corpus above, not a root-corpus content change.
- Regenerated from stellar-tripwire
  [v0.1.4](https://github.com/Protocol-Nok/stellar-tripwire/releases/tag/v0.1.4):
  5 entries, up from 4. Adds `captured-testnet-signed-payload-signer`, the first
  entry taken from a real ledger rather than constructed. See `SOURCE.md` and
  stellar-tripwire's ADR 0003.

### Added
- Initial snapshot: 4 entries, schema version 1. Originally recorded as generated
  from `v0.1.0`; that tag was later found to have never actually published (its
  release workflow never completed — see stellar-tripwire's own changelog). The
  code was the same either way; only the tag name was wrong.

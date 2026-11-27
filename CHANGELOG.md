# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This repo
doesn't cut its own version tags — it tracks the upstream tool's releases, so each
regeneration is logged here under `[Unreleased]`, newest first.

## [Unreleased]

### Changed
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

# Contributing

This repository is a **published snapshot**. If you want to add a shape, fix an
expected value, or add a check kind, do it in
[stellar-tripwire](https://github.com/Protocol-Nok/stellar-tripwire) (see its
`CONTRIBUTING.md`), tag a release, then open a PR here that regenerates from that
tag — `SOURCE.md` has the exact command.

A PR here that hand-edits `manifest.json` or a file under `entries/` without a
corresponding change in `stellar-tripwire` will fail CI's regeneration check.

Bug reports about a specific entry (wrong expected value, a shape that isn't
actually valid) are welcome here; we'll fix it upstream and republish.

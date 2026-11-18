# Upstream source

- Repository: https://github.com/huggingface/pytorch-image-models
- Version: v1.0.31
- Commit: `d90ea08620e684ade06b61bed382bb4f42767b1d`

No upstream snapshot is vendored in this repository: the official source, tests and
weights are fetched from upstream at the commit above. `upstream/lock.json` is the
machine-readable copy of that declaration; `support/upstream-suites.json` records the
runnable test selection (currently empty — no run has been registered). The source
check runs in `tools/upstream_inventory.py` and in the host contracts.

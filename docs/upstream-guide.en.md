# Upstream guide

Upstream: https://github.com/huggingface/pytorch-image-models @ `d90ea08620e684ade06b61bed382bb4f42767b1d` (v1.0.31).

- The official tests live in the upstream checkout (`tests/` or `test/`); run them the
  upstream way;
- No upstream snapshot is vendored here: `upstream/lock.json` fixes the source and
  `support/upstream-suites.json` records runnable selections; see `upstream/README.md`
  for why;
- Failures are recorded as upstream defects here, never worked around.

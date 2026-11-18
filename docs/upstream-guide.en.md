# Upstream guide

Upstream: https://github.com/huggingface/pytorch-image-models @ `d90ea08620e684ade06b61bed382bb4f42767b1d` (v1.0.31).

- The official examples and tests live in the upstream checkout and are run the upstream
  way; this repository copies no example code;
- `upstream/lock.json` fixes the source and records the example inventory (path, kind
  and entry point); `support/tasks.json` is the task view of that inventory;
- `upstream/snapshot/` is a verbatim copy of the selected official tests and their
  licence, with each file's SHA-256 in `upstream/lock.json`;
- `support/upstream-suites.json` records the runnable selections from that snapshot;
  run them with `tools/run_upstream_tests.py`;
- Failures are recorded as upstream defects here, never worked around.

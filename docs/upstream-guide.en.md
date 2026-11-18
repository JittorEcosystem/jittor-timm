# Upstream guide

Upstream: https://github.com/huggingface/pytorch-image-models @ `d90ea08620e684ade06b61bed382bb4f42767b1d` (v1.0.31).

- The official examples and tests live in the upstream checkout and are run the upstream
  way; this repository copies no example code;
- `upstream/lock.json` fixes the source and records the example inventory (path, kind
  and entry point); `support/tasks.json` is the task view of that inventory;
- `support/upstream-suites.json` records runnable test selections (currently empty — no
  run has been registered);
- Failures are recorded as upstream defects here, never worked around.

# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests come first, followed by upstream examples. Select a device status to see the scope, run evidence or reason for a blocker.

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.en.md) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Verified](validation.en.md#unit-tests)<br>48 selected test nodes |
| [Model training](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py) | [Unverified](validation.en.md#train) | [Verified](validation.en.md#train)<br>1 recorded run | [Not applicable](validation.en.md#train) | [Verified](validation.en.md#train)<br>1 recorded run |
| [Model validation](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py) | [Unverified](validation.en.md#validate) | [Verified](validation.en.md#validate)<br>1 recorded run | [Not applicable](validation.en.md#validate) | [Verified](validation.en.md#validate)<br>1 recorded run |
| [Model inference](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py) | [Unverified](validation.en.md#inference) | [Verified](validation.en.md#inference)<br>1 recorded run | [Not applicable](validation.en.md#inference) | [Verified](validation.en.md#inference)<br>1 recorded run |
| [Benchmark](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py) | [Unverified](validation.en.md#benchmark) | [Verified](validation.en.md#benchmark)<br>1 recorded run | [Not applicable](validation.en.md#benchmark) | [Verified](validation.en.md#benchmark)<br>1 recorded run |
| [Bulk runner](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py) | [Unverified](validation.en.md#bulk-runner) | [Verified](validation.en.md#bulk-runner)<br>1 recorded run | [Not applicable](validation.en.md#bulk-runner) | [Verified](validation.en.md#bulk-runner)<br>1 recorded run |
| [ONNX export](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py) | [Unverified](validation.en.md#onnx-export) | [Blocked](validation.en.md#onnx-export) | [Not applicable](validation.en.md#onnx-export) | [Blocked](validation.en.md#onnx-export) |
| [ONNX validation](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py) | [Verified](validation.en.md#onnx-validate)<br>1 recorded run | [Blocked](validation.en.md#onnx-validate) | [Not applicable](validation.en.md#onnx-validate) | [Blocked](validation.en.md#onnx-validate) |
| [Checkpoint averaging](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py) | [Unverified](validation.en.md#avg-checkpoints) | [Verified](validation.en.md#avg-checkpoints)<br>1 recorded run | [Not applicable](validation.en.md#avg-checkpoints) | [Verified](validation.en.md#avg-checkpoints)<br>1 recorded run |
| [Checkpoint cleaning](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py) | [Unverified](validation.en.md#clean-checkpoint) | [Verified](validation.en.md#clean-checkpoint)<br>1 recorded run | [Not applicable](validation.en.md#clean-checkpoint) | [Verified](validation.en.md#clean-checkpoint)<br>1 recorded run |
| [Class weights](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py) | [Unverified](validation.en.md#class-weights) | [Verified](validation.en.md#class-weights)<br>1 recorded run | [Not applicable](validation.en.md#class-weights) | [Verified](validation.en.md#class-weights)<br>1 recorded run |
| [Hyperparameter sweep](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py) | [Unverified](validation.en.md#sweep) | [Verified](validation.en.md#sweep)<br>1 recorded run | [Not applicable](validation.en.md#sweep) | [Verified](validation.en.md#sweep)<br>1 recorded run |

# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Upstream unit tests come first, followed by official tasks. Tasks with a passing record appear first, followed by partially verified tasks. Task names link to examples at the pinned upstream commit. Device statuses link to validation details.

This integration pins [timm v1.0.31](https://github.com/huggingface/pytorch-image-models/tree/d90ea08620e684ade06b61bed382bb4f42767b1d) and [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d).

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Item | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Upstream unit tests](testing.en.md) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Passed](validation.en.md#unit-tests)<br>48 selected test nodes |
| [Model training](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py) | [Unverified](validation.en.md#train) | [Passed](validation.en.md#train)<br>Selected test run | [Not applicable](validation.en.md#train) | [Passed](validation.en.md#train)<br>Official example run |
| [Model validation](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py) | [Unverified](validation.en.md#validate) | [Passed](validation.en.md#validate)<br>Selected test run | [Not applicable](validation.en.md#validate) | [Passed](validation.en.md#validate)<br>Official example run |
| [Model inference](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py) | [Unverified](validation.en.md#inference) | [Passed](validation.en.md#inference)<br>Selected test run | [Not applicable](validation.en.md#inference) | [Passed](validation.en.md#inference)<br>Official example run |
| [Benchmark](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py) | [Unverified](validation.en.md#benchmark) | [Passed](validation.en.md#benchmark)<br>Selected test run | [Not applicable](validation.en.md#benchmark) | [Passed](validation.en.md#benchmark)<br>Official example run |
| [Bulk runner](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py) | [Unverified](validation.en.md#bulk-runner) | [Passed](validation.en.md#bulk-runner)<br>Selected test run | [Not applicable](validation.en.md#bulk-runner) | [Passed](validation.en.md#bulk-runner)<br>Official example run |
| [ONNX validation](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py) | [Passed](validation.en.md#onnx-validate)<br>Official example run | [Blocked](validation.en.md#onnx-validate) | [Not applicable](validation.en.md#onnx-validate) | [Blocked](validation.en.md#onnx-validate) |
| [Checkpoint averaging](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py) | [Unverified](validation.en.md#avg-checkpoints) | [Passed](validation.en.md#avg-checkpoints)<br>Selected test run | [Not applicable](validation.en.md#avg-checkpoints) | [Passed](validation.en.md#avg-checkpoints)<br>Official example run |
| [Checkpoint cleaning](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py) | [Unverified](validation.en.md#clean-checkpoint) | [Passed](validation.en.md#clean-checkpoint)<br>Selected test run | [Not applicable](validation.en.md#clean-checkpoint) | [Passed](validation.en.md#clean-checkpoint)<br>Official example run |
| [Class weights](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py) | [Unverified](validation.en.md#class-weights) | [Passed](validation.en.md#class-weights)<br>Selected test run | [Not applicable](validation.en.md#class-weights) | [Passed](validation.en.md#class-weights)<br>Official example run |
| [Hyperparameter sweep](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py) | [Unverified](validation.en.md#sweep) | [Passed](validation.en.md#sweep)<br>Selected test run | [Not applicable](validation.en.md#sweep) | [Passed](validation.en.md#sweep)<br>Official example run |
| [ONNX export](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py) | [Unverified](validation.en.md#onnx-export) | [Blocked](validation.en.md#onnx-export) | [Not applicable](validation.en.md#onnx-export) | [Blocked](validation.en.md#onnx-export) |

Passed applies to the recorded scope. Partially verified indicates incomplete coverage. Blocked means validation could not finish under the current conditions. Unverified means no validation conclusion is recorded. Not applicable means the item is outside the validation scope for that device.

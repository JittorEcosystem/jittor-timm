# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests first, then the common core tasks. A state is upgraded only after a real run bound to the current pin.

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.md) | Unverified | Unverified | Unverified | Verified |
| [Model training](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py) | Unverified | Blocked | Not applicable | Verified |
| [Model validation](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py) | Unverified | Blocked | Not applicable | Verified |
| [Model inference](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py) | Unverified | Blocked | Not applicable | Verified |
| [Benchmark](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py) | Unverified | Unverified | Not applicable | Verified |
| [Bulk runner](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py) | Unverified | Unverified | Not applicable | Verified |
| [ONNX export](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py) | Unverified | Blocked | Not applicable | Blocked |
| [ONNX validation](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py) | Unverified | Blocked | Not applicable | Blocked |
| [Checkpoint averaging](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py) | Unverified | Not applicable | Not applicable | Verified |
| [Checkpoint cleaning](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py) | Unverified | Not applicable | Not applicable | Verified |
| [Class weights](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py) | Unverified | Not applicable | Not applicable | Verified |
| [Hyperparameter sweep](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py) | Unverified | Unverified | Not applicable | Verified |

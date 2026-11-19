# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Verified |

**Official suites / Ascend**

- `smoke`: 48 collected, 48 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d90ea08620e6`

<a id="train"></a>

## Model training

Upstream example: [`train.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train.py |

Evidence: `train:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="validate"></a>

## Model validation

Upstream example: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite validate.py |

Evidence: `validate:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="inference"></a>

## Model inference

Upstream example: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite inference.py |

Evidence: `inference:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="benchmark"></a>

## Benchmark

Upstream example: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: at this pin train.py/benchmark.py stop in timm.optim because torch.optim lacks Adadelta/Adamax and friends; with the compat declarations from Jittor/jittor#18190, benchmark.py --model resnet18 -b 4 --img-size 224 --device cuda --num-warm-iter 2 --num-bench-iter 10 --bench inference runs to exit 0 (infer_step_time 2.841 s, infer_batch_size 4). It can be recorded as verified as soon as that PR lands. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="bulk-runner"></a>

## Bulk runner

Upstream example: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite bulk_runner.py |

Evidence: `bulk-runner:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="onnx-export"></a>

## ONNX export

Upstream example: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="onnx-validate"></a>

## ONNX validation

Upstream example: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="avg-checkpoints"></a>

## Checkpoint averaging

Upstream example: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite avg_checkpoints.py |

Evidence: `avg-checkpoints:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="clean-checkpoint"></a>

## Checkpoint cleaning

Upstream example: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite clean_checkpoint.py |

Evidence: `clean-checkpoint:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="class-weights"></a>

## Class weights

Upstream example: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite class_weights.py |

Evidence: `class-weights:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="sweep"></a>

## Hyperparameter sweep

Upstream example: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite sweep.py |

Evidence: `sweep:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

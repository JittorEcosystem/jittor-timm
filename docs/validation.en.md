# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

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

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm train.py: one epoch of resnet18 on a 2-class 64x64 ImageFolder, checkpoint written |

Evidence: `train:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:train:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="validate"></a>

## Model validation

Upstream example: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite validate.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm validate.py: official validation loop on the trained checkpoint |

Evidence: `validate:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:validate:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="inference"></a>

## Model inference

Upstream example: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite inference.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm inference.py: per-image predictions on the validation folder |

Evidence: `inference:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:inference:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="benchmark"></a>

## Benchmark

Upstream example: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite benchmark.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm benchmark.py: official inference and train-step benchmark |

Evidence: `benchmark:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:benchmark:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="bulk-runner"></a>

## Bulk runner

Upstream example: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite bulk_runner.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm bulk_runner.py: launched validate.py for both official resnet18 input configs (224 and 288) |

Evidence: `bulk-runner:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:bulk-runner:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="onnx-export"></a>

## ONNX export

Upstream example: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: torch.onnx export is explicitly unsupported by the jittor torch shim (compat/installers/compiler.py onnx_export raises NotImplementedError); torch.onnx.TrainingMode is now present so the example reaches that explicit error. |

<a id="onnx-validate"></a>

## ONNX validation

Upstream example: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Verified | The official validation script processed eight synthetic images. Jittor CPU handled loading and preprocessing, and ONNX Runtime 1.32 ran inference on CPU. Native PyTorch exported ResNet-18 with onnx_export.py at the same upstream commit. The synthetic inputs exercise the workflow. |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Native PyTorch exported ResNet-18 with onnx_export.py at the pinned upstream commit. The official onnx_validate.py processed eight synthetic images with ONNX Runtime 1.32 on CPU. This installation has no Ascend execution provider, so Ascend validation remains blocked. |

Evidence: `example:onnx-validate:cpu` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="avg-checkpoints"></a>

## Checkpoint averaging

Upstream example: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite avg_checkpoints.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm avg_checkpoints.py: averaged model_best and checkpoint-0 into avg.pth.tar |

Evidence: `avg-checkpoints:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:avg-checkpoints:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="clean-checkpoint"></a>

## Checkpoint cleaning

Upstream example: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite clean_checkpoint.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm clean_checkpoint.py: stripped and re-hashed last.pth.tar |

Evidence: `clean-checkpoint:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:clean-checkpoint:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="class-weights"></a>

## Class weights

Upstream example: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite class_weights.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm class_weights.py: class-frequency weights for the synthetic ImageFolder |

Evidence: `class-weights:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:class-weights:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="sweep"></a>

## Hyperparameter sweep

Upstream example: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite sweep.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm sweep.py: planned and ran the two-trial lr grid, results.csv written |

Evidence: `sweep:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:sweep:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

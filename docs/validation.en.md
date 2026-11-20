# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Passed |

**Official suites / Ascend**

- `smoke`: 48 collected, 48 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d90ea08620e6`

<a id="train"></a>

## Model training

Upstream example: [`train.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm train.py: one epoch of resnet18 on a 2-class 64x64 ImageFolder, checkpoint written |

See `train:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:train:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="validate"></a>

## Model validation

Upstream example: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite validate.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm validate.py: official validation loop on the trained checkpoint |

See `validate:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:validate:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="inference"></a>

## Model inference

Upstream example: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite inference.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm inference.py: per-image predictions on the validation folder |

See `inference:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:inference:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="benchmark"></a>

## Benchmark

Upstream example: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite benchmark.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm benchmark.py: official inference and train-step benchmark |

See `benchmark:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:benchmark:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="bulk-runner"></a>

## Bulk runner

Upstream example: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite bulk_runner.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm bulk_runner.py: launched validate.py for both official resnet18 input configs (224 and 288) |

See `bulk-runner:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:bulk-runner:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="onnx-validate"></a>

## ONNX validation

Upstream example: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Passed | The official validation script processed eight synthetic images. Jittor CPU handled loading and preprocessing, and ONNX Runtime 1.32 ran inference on CPU. Native PyTorch exported ResNet-18 with onnx_export.py at the same upstream commit. The synthetic inputs exercise the workflow. |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Native PyTorch exported ResNet-18 with onnx_export.py at the pinned upstream commit. The official onnx_validate.py processed eight synthetic images with ONNX Runtime 1.32 on CPU. The installed ONNX Runtime 1.32 has no Ascend execution provider. A separate device check used ATC 9.0 to compile the same ONNX file to OM with a fixed 1×3×32×32 input, then ran one synthetic tensor through AscendCL on one 910B3. Against CPU ONNX Runtime, the maximum absolute difference across 1,000 outputs was 9.39e-5 and the top-five order matched. Running the pinned validator through a local wrapper then completed eight synthetic images with pinned Jittor preprocessing and AscendCL OM inference in a separate process. All eight images matched CPU ONNX Runtime in top-five order and the largest absolute logit difference was 1.06e-4. ONNX Runtime CANN 1.22.1 imported with NumPy 1.26.4. Running the official validator with the CANN provider and pinned Jittor in one process reproduced ACL_ERROR_REPEAT_INITIALIZE. A native PyTorch control reached inference with the same provider on CANN 9.0. Graph mode failed in aclgrphBuildInitialize and per-operator mode failed at the first Conv in aclopCompileAndExecute. The official validator remains blocked with this provider setup. |

See `example:onnx-validate:cpu` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="avg-checkpoints"></a>

## Checkpoint averaging

Upstream example: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite avg_checkpoints.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm avg_checkpoints.py: averaged model_best and checkpoint-0 into avg.pth.tar |

See `avg-checkpoints:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:avg-checkpoints:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="clean-checkpoint"></a>

## Checkpoint cleaning

Upstream example: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite clean_checkpoint.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm clean_checkpoint.py: stripped and re-hashed last.pth.tar |

See `clean-checkpoint:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:clean-checkpoint:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="class-weights"></a>

## Class weights

Upstream example: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite class_weights.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm class_weights.py: class-frequency weights for the synthetic ImageFolder |

See `class-weights:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:class-weights:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sweep"></a>

## Hyperparameter sweep

Upstream example: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite sweep.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm sweep.py: planned and ran the two-trial lr grid, results.csv written |

See `sweep:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:sweep:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="onnx-export"></a>

## ONNX export

Upstream example: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ran the pinned upstream onnx_export.py on one Ascend 910B3 with the pinned Jittor version, a local ResNet-18 checkpoint, and 32×32 inputs. The script reached torch.onnx.export, raised NotImplementedError, and exited with status 1 before creating an ONNX file. |

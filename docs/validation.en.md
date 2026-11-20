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
| NVIDIA / CUDA | Blocked | The wheels built from the combined Jittor candidate b64b57b87 completed one ResNet-18 epoch with 20 training and 20 validation images, saved the training checkpoint, and achieved 15% validation top-1. RTX 4090 with zero backend fallback. The pinned framework remains unverified. Slurm 194667. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm train.py: one epoch of resnet18 on a 2-class 64x64 ImageFolder, checkpoint written |

Evidence: `example:train:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="validate"></a>

## Model validation

Upstream example: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The wheels built from the combined Jittor candidate b64b57b87 loaded the candidate's training checkpoint and validated all 20 images. RTX 4090 with zero backend fallback. The pinned framework remains unverified. Slurm 194667. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm validate.py: official validation loop on the trained checkpoint |

Evidence: `example:validate:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="inference"></a>

## Model inference

Upstream example: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The wheels built from the combined Jittor candidate b64b57b87 loaded the candidate's training checkpoint and wrote 20 probability rows for 20 images. RTX 4090 with zero backend fallback. The pinned framework remains unverified. Slurm 194667. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm inference.py: per-image predictions on the validation folder |

Evidence: `example:inference:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="benchmark"></a>

## Benchmark

Upstream example: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | The wheels built from the combined Jittor candidate b64b57b87 completed the ResNet-18 FP32 benchmark at 224×224 with batch size four, two warmup iterations, and ten measured iterations, reaching 1325.8 images/s. RTX 4090 with zero backend fallback. The pinned framework remains unverified. Slurm 194667. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm benchmark.py: official inference and train-step benchmark |

Evidence: `example:benchmark:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="bulk-runner"></a>

## Bulk runner

Upstream example: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | The wheels built from the combined Jittor candidate b64b57b87 completed both official validation subprocesses at input sizes 224 and 288 using the candidate's training checkpoint. RTX 4090 with zero backend fallback. The pinned framework remains unverified. Slurm 194667. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm bulk_runner.py: launched validate.py for both official resnet18 input configs (224 and 288) |

Evidence: `example:bulk-runner:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="onnx-export"></a>

## ONNX export

Upstream example: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | The stock CPU exporter on integrated Jittor 10ba0dd8 stopped at torch.onnx.TrainingMode. Native PyTorch exported the same ResNet-18 checkpoint and completed the forward comparison, job 195115. |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: torch.onnx export is explicitly unsupported by the jittor torch shim (compat/installers/compiler.py onnx_export raises NotImplementedError); torch.onnx.TrainingMode is now present so the example reaches that explicit error. |

<a id="onnx-validate"></a>

## ONNX validation

Upstream example: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The locked framework lacks torch.fx.Tracer during import, job 195118. On integrated Jittor 10ba0dd8, the stock validator processed all 20 images with CPUExecutionProvider using an ONNX graph exported by native PyTorch from the same Jittor-trained weights. Top-1 10.0% and Top-5 55.0% matched native preprocessing, job 195115. |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 with onnx 1.23 installed: onnx_export.py reaches torch.onnx.TrainingMode in timm/utils/onnx.py and raises AttributeError — jittor-compat does not implement the torch.onnx export surface; onnx_validate.py needs the exported .onnx file and is blocked for the same reason. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: onnxruntime 1.32 imports, but this task validates a timm-exported ONNX model and torch.onnx export is unsupported, so no input model can be produced. |

<a id="avg-checkpoints"></a>

## Checkpoint averaging

Upstream example: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The pinned framework lacks torch.fx.Tracer during timm import. The wheels built from the combined Jittor candidate b64b57b87 produced 122 averaged ResNet-18 tensors matching NumPy. AMD EPYC 7543 with zero backend fallback. Slurm 194668. |
| NVIDIA / CUDA | Not applicable | The upstream script loads checkpoint tensors onto the CPU and averages them there. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm avg_checkpoints.py: averaged model_best and checkpoint-0 into avg.pth.tar |

Evidence: `example:avg-checkpoints:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="clean-checkpoint"></a>

## Checkpoint cleaning

Upstream example: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The pinned framework lacks torch.fx.Tracer during timm import. The wheels built from the combined Jittor candidate b64b57b87 produced 122 cleaned model tensors matching their inputs. AMD EPYC 7543 with zero backend fallback. Slurm 194668. |
| NVIDIA / CUDA | Not applicable | The upstream script loads the checkpoint onto the CPU and resaves the model weights. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm clean_checkpoint.py: stripped and re-hashed last.pth.tar |

Evidence: `example:clean-checkpoint:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="class-weights"></a>

## Class weights

Upstream example: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The pinned framework lacks torch.fx.Tracer during timm import. The wheels built from the combined Jittor candidate b64b57b87 counted 20 samples, with two in each of ten classes. AMD EPYC 7543 with zero backend fallback. Slurm 194668. |
| NVIDIA / CUDA | Not applicable | The upstream script counts dataset labels and computes class weights on the host. It has no CUDA execution entry point. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm class_weights.py: class-frequency weights for the synthetic ImageFolder |

Evidence: `example:class-weights:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="sweep"></a>

## Hyperparameter sweep

Upstream example: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Unverified | The wheels built from the combined Jittor candidate b64b57b87 launched the real ResNet-18 training subprocess and completed one learning-rate trial with a saved checkpoint. RTX 4090 with zero backend fallback. The pinned framework remains unverified. Slurm 194667. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | timm sweep.py: planned and ran the two-trial lr grid, results.csv written |

Evidence: `example:sweep:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

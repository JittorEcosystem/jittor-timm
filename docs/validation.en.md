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
| NVIDIA / CUDA | Blocked | Stock train.py on clean Jittor 10ba0dd82 completed a CIFAR-10 epoch on one RTX 4090. All 50,000 training images were used in 1,000 batches and the checkpoint contained 122 finite model tensors. The runtime used JT_NO_FUSE=1 and recorded zero backend fallbacks. Slurm 195480. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043455556) The exact lock fails at import because torch.fx.Tracer is missing. Jobs 196595 and 196597. [Exact lock reproduction](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056599527) The FX and Sequential backport passed import and then hit a requires-grad leaf error in ColorJitter's torch.empty(1).uniform_. Native Torch completed all 1,000 updates on 50,000 images and reloaded its checkpoint on all 10,000 test images at Top-1 37.86% and Top-5 89.25%. With the factory-gradient correction, the backport completed the same augmented 50,000-image training in 1,000 updates and saved 122 finite checkpoint tensors. It reloaded the checkpoint across all 10,000 test images at Top-1 39.96% and Top-5 89.70%. Both stages recorded zero CUDA fallback attempts. Jobs 196604, 196614, and 196615. [Control and reproduction](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056666577) [Complete backport training and reload](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056833356) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm train.py: one epoch of resnet18 on a 2-class 64x64 ImageFolder, checkpoint written |

See `example:train:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="validate"></a>

## Model validation

Upstream example: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Stock validate.py on clean Jittor 10ba0dd82 reloaded the ResNet-18 checkpoint and evaluated all 10,000 CIFAR-10 test images in 157 batches on one RTX 4090. Top-1 was 39.89% and Top-5 was 89.24%, with zero backend fallbacks. Slurm 195480. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043455556) The exact lock fails at import because torch.fx.Tracer is missing. Jobs 196595 and 196597. [Exact lock reproduction](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056599527) The FX and Sequential backport evaluated all 10,000 images with the shared ResNet-18 checkpoint at Top-1 39.89% and Top-5 89.24%, with zero CUDA fallback attempts. Job 196604. [Backport evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056645278) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm validate.py: official validation loop on the trained checkpoint |

See `example:validate:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="inference"></a>

## Model inference

Upstream example: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Jittor 10ba0dd82 and native PyTorch used stock inference.py with the same ResNet-18 checkpoint on an RTX 4090, each emitting 10 logits for all 10,000 CIFAR-10 test images. All top-1 predictions matched with the script defaults. With matched IEEE FP32 at model execution, the preprocessed tensors were byte-identical and the maximum error over 100,000 logits was 4.53e-6. Jittor recorded zero backend fallbacks. Slurm 195667 and 195676. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7045060834) The exact lock fails at import because torch.fx.Tracer is missing. Jobs 196595 and 196597. [Exact lock reproduction](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056599527) The FX and Sequential backport matched 9,999 of 10,000 native top-1 predictions with the stock precision defaults and the same checkpoint. With matched IEEE FP32, preprocessing was byte-identical, all 10,000 top-1 predictions matched, and the maximum absolute error across 100,000 logits was 4.53e-6 with zero CUDA fallback attempts. Jobs 196604 and 196616. [Precision control](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056666577) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm inference.py: per-image predictions on the validation folder |

See `example:inference:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="benchmark"></a>

## Benchmark

Upstream example: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The locked framework lacks torch.fx.Tracer when importing stock benchmark.py (Slurm 195748). Integrated Jittor 10ba0dd82 ran two warmup and ten measured iterations for ResNet-18 at 224×224 and batch 4, reaching 1,273.29 images/s on an RTX 4090 with zero backend fallback. Slurm 195749. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7046753528) The lock candidate with FX and related ports completed the stock ResNet-18 benchmark at 224×224, batch size 4, two warm-ups, and ten measured iterations on one RTX 4090. Throughput was 994.61 images per second with zero CUDA fallbacks. Job 196186. [Lock candidate](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7052873247) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm benchmark.py: official inference and train-step benchmark |

See `example:benchmark:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="bulk-runner"></a>

## Bulk runner

Upstream example: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The locked framework lacks torch.fx.Tracer when importing stock bulk_runner.py (Slurm 195748). Integrated Jittor 10ba0dd82 ran two stock validation subprocesses on an RTX 4090 at input sizes 224 and 288, each over all 10,000 CIFAR-10 test images, with Top-1 23.05% and 19.82% and zero backend fallback. Slurm 195749. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7046753528) The lock candidate with FX and related ports completed both stock CIFAR-10 bulk validation profiles. Top-1 accuracy was 23.05% at 224×224 and 19.82% at 288×288, with zero CUDA fallbacks in both children. Job 196186. [Lock candidate](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7052945396) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm bulk_runner.py: launched validate.py for both official resnet18 input configs (224 and 288) |

See `example:bulk-runner:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="onnx-validate"></a>

## ONNX validation

Upstream example: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Passed | The official validation script processed eight synthetic images. Jittor CPU handled loading and preprocessing, and ONNX Runtime 1.32 ran inference on CPU. Native PyTorch exported ResNet-18 with onnx_export.py at the same upstream commit. The synthetic inputs exercise the workflow. Framework candidate 11836ef17 and native PyTorch independently exported the same checkpoint. The stock validator ran all 10,000 CIFAR-10 test images in 157 batches on CPUExecutionProvider for each graph. Both reported Top-1 40.25% and Top-5 89.41%, and Jittor recorded zero backend fallbacks. Slurm 195481. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043861677) |
| NVIDIA / CUDA | Blocked | The locked framework lacks torch.fx.Tracer when the stock validator imports. ResNet-18 graphs from candidate 11836ef17 and native PyTorch were both validated on all 10,000 CIFAR-10 test images on an RTX 4090. ONNX Runtime 1.27.0 selected CUDAExecutionProvider with CPU fallback disabled, and all 7,693 operator invocations per session ran on CUDA. Preprocessed inputs were byte-identical, all top-1 predictions agreed, and the maximum logit difference was 1.91e-6. Slurm 195722 and 195730. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7045951403) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Native PyTorch exported ResNet-18 with onnx_export.py at the pinned upstream commit. The official onnx_validate.py processed eight synthetic images with ONNX Runtime 1.32 on CPU. The installed ONNX Runtime 1.32 has no Ascend execution provider. A separate device check used ATC 9.0 to compile the same ONNX file to OM with a fixed 1×3×32×32 input, then ran one synthetic tensor through AscendCL on one 910B3. Against CPU ONNX Runtime, the maximum absolute difference across 1,000 outputs was 9.39e-5 and the top-five order matched. Running the pinned validator through a local wrapper then completed eight synthetic images with pinned Jittor preprocessing and AscendCL OM inference in a separate process. All eight images matched CPU ONNX Runtime in top-five order and the largest absolute logit difference was 1.06e-4. ONNX Runtime CANN 1.22.1 imported with NumPy 1.26.4. Running the official validator with the CANN provider and pinned Jittor in one process reproduced ACL_ERROR_REPEAT_INITIALIZE. A native PyTorch control reached inference with the same provider on CANN 9.0. Graph mode failed in aclgrphBuildInitialize and per-operator mode failed at the first Conv in aclopCompileAndExecute. The official validator remains blocked with this provider setup. |

See `example:onnx-validate:cpu` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="avg-checkpoints"></a>

## Checkpoint averaging

Upstream example: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | The pinned framework lacks torch.fx.Tracer during timm import. The wheels built from the combined Jittor candidate b64b57b87 produced 122 averaged ResNet-18 tensors matching NumPy. AMD EPYC 7543 with zero backend fallback. Slurm 194668. |
| NVIDIA / CUDA | Not applicable | The upstream script loads checkpoint tensors onto the CPU and averages them there. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm avg_checkpoints.py: averaged model_best and checkpoint-0 into avg.pth.tar |

See `example:avg-checkpoints:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="clean-checkpoint"></a>

## Checkpoint cleaning

Upstream example: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | The pinned framework lacks torch.fx.Tracer during timm import. The wheels built from the combined Jittor candidate b64b57b87 produced 122 cleaned model tensors matching their inputs. AMD EPYC 7543 with zero backend fallback. Slurm 194668. |
| NVIDIA / CUDA | Not applicable | The upstream script loads the checkpoint onto the CPU and resaves the model weights. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm clean_checkpoint.py: stripped and re-hashed last.pth.tar |

See `example:clean-checkpoint:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="class-weights"></a>

## Class weights

Upstream example: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | The pinned framework lacks torch.fx.Tracer during timm import. The wheels built from the combined Jittor candidate b64b57b87 counted 20 samples, with two in each of ten classes. AMD EPYC 7543 with zero backend fallback. Slurm 194668. |
| NVIDIA / CUDA | Not applicable | The upstream script counts dataset labels and computes class weights on the host. It has no CUDA execution entry point. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm class_weights.py: class-frequency weights for the synthetic ImageFolder |

See `example:class-weights:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sweep"></a>

## Hyperparameter sweep

Upstream example: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The locked framework lacks torch.fx.Tracer when importing stock sweep.py (Slurm 195748). Integrated Jittor 10ba0dd82 completed two ResNet-18 trials at effective learning rates 0.001 and 0.002 on an RTX 4090. Each covered all 50,000 training and 10,000 test images, saved 122 finite checkpoint tensors, and recorded zero backend fallback. Top-1 was 34.69% and 36.27%, respectively. Slurm 195770. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7046753528) The lock candidate with FX and related ports completed both stock sweep trials on RTX 4090 with warm-up and cooldown disabled. Logs confirmed effective learning rates of 0.001 and 0.002. Each trial covered one epoch over all 50,000 CIFAR-10 training images and evaluated 10,000 test images. Top-1 accuracy was 35.29% and 36.85%, respectively. Each checkpoint had 122 finite tensors and zero CUDA fallbacks were recorded. Job 196229. [Lock candidate](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7053133013) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | timm sweep.py: planned and ran the two-trial lr grid, results.csv written |

See `example:sweep:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="onnx-export"></a>

## ONNX export

Upstream example: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | The stock exporter on 10ba0dd8 stopped at torch.onnx.TrainingMode. Framework candidate 11836ef17 exported the ResNet-18 checkpoint trained on all CIFAR-10 training images and passed the ONNX checker and forward comparison. The independent Jittor and native PyTorch exports of the same weights differed by at most 4.77e-7 in logits over three input shapes. Slurm 195481. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043861677) A later candidate completed the stock CPU export and FX forward check for the default MobileNetV3 Large 100 using the published weights. Against the native PyTorch export, the 1,000-class logits differed by at most 1.30e-6 across three input shapes. Slurm 195642. [Default-model evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7044557801) |
| NVIDIA / CUDA | Blocked | The locked framework lacks torch.onnx.TrainingMode. On framework candidate 11836ef17, the focused test exported a warmed convolutional model on an RTX 4090 and matched ONNX Runtime over dynamic input sizes with zero backend fallbacks. The stock timm CLI result is recorded in the CPU row. Slurm 195428. [Validation evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7042441725) Framework candidate 11836ef17 with the MobileNetV3 export fix completed the original timm script's CUDA forward and dynamic-shape ONNX export on one RTX 4090, using the official MobileNetV3 Large 100 weights. ONNX Runtime 1.27.0 executed both artifacts on CUDA with CPU fallback disabled. The 1,000 logits per input differed by at most 1.79e-6 across three input shapes. Jittor recorded zero fallbacks. Job 197005. [Parity evidence](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7059485923) [Framework candidate](https://github.com/Jittor/jittor/pull/18232) The source package used in job 197005 matches the patch and all 1,500 implementation and build files of the current #18232 head 1b5fdefb2 byte for byte. [Review revision check](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7082828421) Mainline Jittor adf3cd45e reran the stock MobileNetV3 Large 100 export on an RTX 4090 using the same pretrained weights. ONNX Runtime 1.27.0 executed both the native and Jittor graphs on CUDA with CPU fallback disabled. The maximum absolute difference across all 1,000 logits at three dynamic input shapes was 1.79e-6. Jittor recorded zero backend fallbacks. Slurm job 199540. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ran the pinned upstream onnx_export.py on one Ascend 910B3 with the pinned Jittor version, a local ResNet-18 checkpoint, and 32×32 inputs. The script reached torch.onnx.export, raised NotImplementedError, and exited with status 1 before creating an ONNX file. |

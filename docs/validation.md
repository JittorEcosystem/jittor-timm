# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 通过 |

**官方套件 / Ascend**

- `smoke`：采集 48、通过 48、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `d90ea08620e6`

<a id="train"></a>

## 模型训练

上游示例: [`train.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm train.py: one epoch of resnet18 on a 2-class 64x64 ImageFolder, checkpoint written |

运行记录见 [support/results.json](../support/results.json) 中的 `train:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:train:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="validate"></a>

## 模型验证

上游示例: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite validate.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm validate.py: official validation loop on the trained checkpoint |

运行记录见 [support/results.json](../support/results.json) 中的 `validate:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:validate:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="inference"></a>

## 模型推理

上游示例: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite inference.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm inference.py: per-image predictions on the validation folder |

运行记录见 [support/results.json](../support/results.json) 中的 `inference:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:inference:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="benchmark"></a>

## 基准测速

上游示例: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite benchmark.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm benchmark.py: official inference and train-step benchmark |

运行记录见 [support/results.json](../support/results.json) 中的 `benchmark:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:benchmark:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="bulk-runner"></a>

## 批量运行

上游示例: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite bulk_runner.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm bulk_runner.py: launched validate.py for both official resnet18 input configs (224 and 288) |

运行记录见 [support/results.json](../support/results.json) 中的 `bulk-runner:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:bulk-runner:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="onnx-validate"></a>

## ONNX 验证

上游示例: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 通过 | 官方验证脚本处理 8 张合成图像。Jittor CPU 提供数据加载与预处理，ONNX Runtime 1.32 在 CPU 上执行推理。ResNet-18 由同一上游提交的 onnx_export.py 在原生 PyTorch 中导出。合成样本用于验证流程。 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：装好 onnx 1.23 后，onnx_export.py 在 timm/utils/onnx.py 读到 torch.onnx.TrainingMode 时报 AttributeError——jittor-compat 没有实现 torch.onnx 导出面；onnx_validate.py 依赖导出的 .onnx 文件，因此同样阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用原生 PyTorch 从同一上游提交的 onnx_export.py 导出 ResNet-18 后，onnx_validate.py 在 ONNX Runtime 1.32 的 CPU 上跑完 8 张合成图像。本机 ONNX Runtime 1.32 未注册 Ascend 执行提供程序。单独验证了同一个 ONNX 文件的 Ascend 推理。ATC 9.0 使用固定输入 1×3×32×32 转成 OM，AscendCL 在一张 910B3 上对一条合成张量执行前向。与 CPU ONNX Runtime 的 1000 个输出比较，最大绝对差为 9.39e-5，Top-5 顺序一致。随后在固定 Jittor 环境运行同一上游验证脚本，用本地包装器把推理调用交给独立进程中的 AscendCL OM，完成 8 张合成图片。相同预处理输入与 CPU ONNX Runtime 比较，8 张图片的 Top-5 顺序全部一致，logit 最大绝对差为 1.06e-4。随后安装 onnxruntime-cann 1.22.1，改用 NumPy 1.26.4 后可导入。固定 Jittor 与 CANN EP 在同一进程初始化时复现 ACL_ERROR_REPEAT_INITIALIZE。原生 PyTorch 对照达到推理阶段，CANN 9.0 的整图模式在 aclgrphBuildInitialize 失败，逐算子模式在首个 Conv 的 aclopCompileAndExecute 失败。官方脚本仍无法通过这个执行提供程序完成 Ascend 验证。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:onnx-validate:cpu`（`python tools/run_upstream_tests.py` 生成）。

<a id="avg-checkpoints"></a>

## 权重平均

上游示例: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite avg_checkpoints.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm avg_checkpoints.py: averaged model_best and checkpoint-0 into avg.pth.tar |

运行记录见 [support/results.json](../support/results.json) 中的 `avg-checkpoints:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:avg-checkpoints:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="clean-checkpoint"></a>

## 检查点清理

上游示例: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite clean_checkpoint.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm clean_checkpoint.py: stripped and re-hashed last.pth.tar |

运行记录见 [support/results.json](../support/results.json) 中的 `clean-checkpoint:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:clean-checkpoint:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="class-weights"></a>

## 类别权重

上游示例: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite class_weights.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm class_weights.py: class-frequency weights for the synthetic ImageFolder |

运行记录见 [support/results.json](../support/results.json) 中的 `class-weights:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:class-weights:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="sweep"></a>

## 超参扫描

上游示例: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite sweep.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm sweep.py: planned and ran the two-trial lr grid, results.csv written |

运行记录见 [support/results.json](../support/results.json) 中的 `sweep:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:sweep:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="onnx-export"></a>

## ONNX 导出

上游示例: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：装好 onnx 1.23 后，onnx_export.py 在 timm/utils/onnx.py 读到 torch.onnx.TrainingMode 时报 AttributeError——jittor-compat 没有实现 torch.onnx 导出面；onnx_validate.py 依赖导出的 .onnx 文件，因此同样阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定 Jittor 版本在单张 Ascend 910B3 上运行固定上游的 onnx_export.py，使用本地 ResNet-18 checkpoint 和 32×32 输入。脚本执行到 torch.onnx.export 时抛出 NotImplementedError，退出码为 1，未生成 ONNX 文件。 |

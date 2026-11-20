# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 已验证 |

**官方套件 / Ascend**

- `smoke`：采集 48、通过 48、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `d90ea08620e6`

<a id="train"></a>

## 模型训练

上游示例: [`train.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 固定版本的 Jittor CUDA 复跑在导入 torchvision FX 特征提取模块时停止。兼容层缺少 torch.fx.Tracer。 另在框架提交 `0ab80932e` 上，ResNet-18 在 RTX 4090 使用合成 ImageFolder 完成一轮训练和验证并保存检查点。后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm train.py: one epoch of resnet18 on a 2-class 64x64 ImageFolder, checkpoint written |

证据：`support/results.json` 的 `example:train:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="validate"></a>

## 模型验证

上游示例: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 固定版本的 Jittor CUDA 复跑在导入 torchvision FX 特征提取模块时停止。兼容层缺少 torch.fx.Tracer。 另在框架提交 `0ab80932e` 上，ResNet-18 在 RTX 4090 使用合成 ImageFolder 完成读取同一检查点并验证 20 张图。后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm validate.py: official validation loop on the trained checkpoint |

证据：`support/results.json` 的 `example:validate:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="inference"></a>

## 模型推理

上游示例: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 固定版本的 Jittor CUDA 复跑在导入 torchvision FX 特征提取模块时停止。兼容层缺少 torch.fx.Tracer。 另在框架提交 `0ab80932e` 上，ResNet-18 在 RTX 4090 使用合成 ImageFolder 完成读取同一检查点并生成 20 条预测。后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm inference.py: per-image predictions on the validation folder |

证据：`support/results.json` 的 `example:inference:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="benchmark"></a>

## 基准测速

上游示例: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | Jittor `0ab80932e` 在 RTX 4090 上完成 ResNet-18 FP32 推理基准，224×224 输入、批大小 4、2 次预热、10 次计时，实测 1320.75 图像/秒，后端回退 0 次。固定 Jittor 版本尚未复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm benchmark.py: official inference and train-step benchmark |

证据：`support/results.json` 的 `example:benchmark:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="bulk-runner"></a>

## 批量运行

上游示例: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | Jittor `0ab80932e` 在 RTX 4090 使用同一个 ResNet-18 检查点完成两条官方验证子进程，输入尺寸分别为 224 和 288。两个子进程均确认 CUDA 分配和零后端回退。固定 Jittor 版本尚未复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm bulk_runner.py: launched validate.py for both official resnet18 input configs (224 and 288) |

证据：`support/results.json` 的 `example:bulk-runner:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="onnx-export"></a>

## ONNX 导出

上游示例: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：装好 onnx 1.23 后，onnx_export.py 在 timm/utils/onnx.py 读到 torch.onnx.TrainingMode 时报 AttributeError——jittor-compat 没有实现 torch.onnx 导出面；onnx_validate.py 依赖导出的 .onnx 文件，因此同样阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：torch.onnx 导出在 jittor torch shim 中明确不受支持（compat/installers/compiler.py 的 onnx_export 直接抛 NotImplementedError）；已补上 torch.onnx.TrainingMode，示例可以走到该显式错误。 |

<a id="onnx-validate"></a>

## ONNX 验证

上游示例: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：装好 onnx 1.23 后，onnx_export.py 在 timm/utils/onnx.py 读到 torch.onnx.TrainingMode 时报 AttributeError——jittor-compat 没有实现 torch.onnx 导出面；onnx_validate.py 依赖导出的 .onnx 文件，因此同样阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：onnxruntime 1.32 已可导入，但本任务要验证由 timm 导出的 ONNX 模型，而 torch.onnx 导出不受支持，无法生成输入模型。 |

<a id="avg-checkpoints"></a>

## 权重平均

上游示例: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 固定 Jittor 提交加载 timm 时缺少 torch.fx.Tracer。Jittor 0ab80932e 在 AMD EPYC 7543 上完成原脚本。 两个实际训练的 ResNet-18 检查点共有 122 个张量，19 个输入张量逐值不同。输出的 122 个张量均与独立 NumPy 平均逐元素一致。 Slurm 194598。 |
| NVIDIA / CUDA | 不适用 | 该上游脚本把检查点张量加载到 CPU 并在 CPU 上求平均。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm avg_checkpoints.py: averaged model_best and checkpoint-0 into avg.pth.tar |

证据：`support/results.json` 的 `example:avg-checkpoints:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="clean-checkpoint"></a>

## 检查点清理

上游示例: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 固定 Jittor 提交加载 timm 时缺少 torch.fx.Tracer。Jittor 0ab80932e 在 AMD EPYC 7543 上完成原脚本。 输出仅包含原检查点的 122 个模型张量，键名和值逐项一致。 Slurm 194598。 |
| NVIDIA / CUDA | 不适用 | 该上游脚本将检查点加载到 CPU，仅保留模型权重后重新保存。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm clean_checkpoint.py: stripped and re-hashed last.pth.tar |

证据：`support/results.json` 的 `example:clean-checkpoint:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="class-weights"></a>

## 类别权重

上游示例: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 固定 Jittor 提交加载 timm 时缺少 torch.fx.Tracer。Jittor 0ab80932e 在 AMD EPYC 7543 上完成原脚本。 在 20 张训练图像上统计 10 类，每类 2 个样本，写出的类别统计与输入一致。 Slurm 194598。 |
| NVIDIA / CUDA | 不适用 | 该上游脚本在主机上统计数据集标签并计算类别权重，无 CUDA 执行入口。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm class_weights.py: class-frequency weights for the synthetic ImageFolder |

证据：`support/results.json` 的 `example:class-weights:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="sweep"></a>

## 超参扫描

上游示例: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | Jittor `0ab80932e` 在 RTX 4090 以合成 ImageFolder 运行一个 ResNet-18 trial，训练一轮并保存检查点。训练子进程确认 CUDA 分配和零后端回退。固定 Jittor 版本尚未复验。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | timm sweep.py: planned and ran the two-trial lr grid, results.csv written |

证据：`support/results.json` 的 `example:sweep:ascend`（`python tools/run_upstream_tests.py` 生成）。

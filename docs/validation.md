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
| NVIDIA / CUDA | 已验证 | official suite train.py |

证据：`support/results.json` 的 `train:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="validate"></a>

## 模型验证

上游示例: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite validate.py |

证据：`support/results.json` 的 `validate:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="inference"></a>

## 模型推理

上游示例: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite inference.py |

证据：`support/results.json` 的 `inference:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="benchmark"></a>

## 基准测速

上游示例: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：本 pin 上 train.py/benchmark.py 在导入 timm.optim 时缺 torch.optim 的 Adadelta/Adamax 等导出；补上 Jittor/jittor#18190 的 compat 声明后，benchmark.py --model resnet18 -b 4 --img-size 224 --device cuda --num-warm-iter 2 --num-bench-iter 10 --bench inference 可跑到 exit 0（infer_step_time 2.841 s、infer_batch_size 4）。PR 合并后即可直接记录为已验证。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="bulk-runner"></a>

## 批量运行

上游示例: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite bulk_runner.py |

证据：`support/results.json` 的 `bulk-runner:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="onnx-export"></a>

## ONNX 导出

上游示例: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：装好 onnx 1.23 后，onnx_export.py 在 timm/utils/onnx.py 读到 torch.onnx.TrainingMode 时报 AttributeError——jittor-compat 没有实现 torch.onnx 导出面；onnx_validate.py 依赖导出的 .onnx 文件，因此同样阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="onnx-validate"></a>

## ONNX 验证

上游示例: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：装好 onnx 1.23 后，onnx_export.py 在 timm/utils/onnx.py 读到 torch.onnx.TrainingMode 时报 AttributeError——jittor-compat 没有实现 torch.onnx 导出面；onnx_validate.py 依赖导出的 .onnx 文件，因此同样阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="avg-checkpoints"></a>

## 权重平均

上游示例: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite avg_checkpoints.py |

证据：`support/results.json` 的 `avg-checkpoints:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="clean-checkpoint"></a>

## 检查点清理

上游示例: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite clean_checkpoint.py |

证据：`support/results.json` 的 `clean-checkpoint:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="class-weights"></a>

## 类别权重

上游示例: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite class_weights.py |

证据：`support/results.json` 的 `class-weights:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="sweep"></a>

## 超参扫描

上游示例: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 已验证 | official suite sweep.py |

证据：`support/results.json` 的 `sweep:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

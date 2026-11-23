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
| NVIDIA / CUDA | 阻塞 | 原版 train.py 在 Jittor 10ba0dd82 和一张 RTX 4090 上完成 CIFAR-10 一轮，1,000 批覆盖 50,000 张训练图像，保存的 122 个模型张量均为有限值。使用 JT_NO_FUSE=1，后端回退为 0。作业 195480。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043455556) 在精确锁定版上原入口导入即缺 torch.fx.Tracer。作业 196595、196597。 [精确锁定复现](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056599527) FX 与 Sequential 补丁解决导入，进入 ColorJitter 后 torch.empty(1).uniform_ 触发 requires-grad leaf 错误。原生 Torch 完成原配置 50,000 张图的全部 1,000 次更新，重载评估全部 10,000 张图，Top-1 37.86%、Top-5 89.25%。加入 factory 梯度修复后，候选完成相同增强配置下全部 50,000 张训练图的 1,000 次更新，保存的 122 个 checkpoint 张量均有限。重载评完全部 10,000 张图，Top-1 39.96%、Top-5 89.70%，两阶段 CUDA 回退 0 次。作业 196604、196614、196615。 [对照与复现](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056666577) [补丁版完整训练及重载](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056833356) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm train.py: one epoch of resnet18 on a 2-class 64x64 ImageFolder, checkpoint written |

运行记录见 [support/results.json](../support/results.json) 中的 `example:train:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="validate"></a>

## 模型验证

上游示例: [`validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 validate.py 在 Jittor 10ba0dd82 和一张 RTX 4090 上重载上述 ResNet-18 检查点，157 批覆盖 CIFAR-10 全部 10,000 张验证图像。Top-1 为 39.89%，Top-5 为 89.24%，后端回退为 0。作业 195480。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043455556) 在精确锁定版上原入口导入即缺 torch.fx.Tracer。作业 196595、196597。 [精确锁定复现](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056599527) FX 与 Sequential 补丁候选使用同一 ResNet-18 checkpoint 评完 10,000 张图，Top-1 39.89%、Top-5 89.24%，CUDA 回退 0 次。作业 196604。 [补丁复验](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056645278) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm validate.py: official validation loop on the trained checkpoint |

运行记录见 [support/results.json](../support/results.json) 中的 `example:validate:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="inference"></a>

## 模型推理

上游示例: [`inference.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | Jittor 10ba0dd82 与原生 PyTorch 在 RTX 4090 上使用原版 inference.py 和同一 ResNet-18 检查点，为 CIFAR-10 全部 10,000 张测试图输出 10 类 logits。原版默认运行的 Top-1 预测全部一致。统一前向精度为 IEEE FP32 后，两侧预处理张量逐字节一致，100,000 个 logits 最大差 4.53e-6，Jittor 回退 0 次。作业 195667、195676。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7045060834) 在精确锁定版上原入口导入即缺 torch.fx.Tracer。作业 196595、196597。 [精确锁定复现](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056599527) FX 与 Sequential 补丁候选按原脚本默认精度复验同一 checkpoint，10,000 个 top-1 类别中的 9,999 个与原生一致。匹配 IEEE FP32 后预处理输入逐字节一致，10,000 个类别全部匹配，100,000 个 logits 的最大绝对差 4.53e-6，CUDA 回退 0 次。作业 196604、196616。 [精度复验](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7056666577) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm inference.py: per-image predictions on the validation folder |

运行记录见 [support/results.json](../support/results.json) 中的 `example:inference:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="benchmark"></a>

## 基准测速

上游示例: [`benchmark.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在导入原版 benchmark.py 时缺少 torch.fx.Tracer（作业 195748）。集成 Jittor 10ba0dd82 在 RTX 4090 用 ResNet-18、224×224 和批大小 4 完成两次预热及十次计时，吞吐量 1,273.29 张/秒，后端回退 0 次。作业 195749。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7046753528) 锁定版加 FX 等移植的候选完成原版 ResNet-18 基准。单卡 RTX 4090、224×224、批大小 4、预热 2 次、测量 10 次，吞吐为 994.61 张/秒，CUDA 回退 0 次。作业 196186。 [锁定版候选](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7052873247) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm benchmark.py: official inference and train-step benchmark |

运行记录见 [support/results.json](../support/results.json) 中的 `example:benchmark:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="bulk-runner"></a>

## 批量运行

上游示例: [`bulk_runner.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在导入原版 bulk_runner.py 时缺少 torch.fx.Tracer（作业 195748）。集成 Jittor 10ba0dd82 在 RTX 4090 完成 224 和 288 输入尺寸的两条原版 CUDA 验证子进程，每条覆盖 CIFAR-10 的全部 10,000 张测试图，Top-1 分别为 23.05% 和 19.82%，后端回退 0 次。作业 195749。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7046753528) 锁定版加 FX 等移植的候选完成相同的两组 CIFAR-10 原版批量验证，Top-1 分别为 23.05%（224×224）和 19.82%（288×288），两个 CUDA 子进程均无回退。作业 196186。 [锁定版候选](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7052945396) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm bulk_runner.py: launched validate.py for both official resnet18 input configs (224 and 288) |

运行记录见 [support/results.json](../support/results.json) 中的 `example:bulk-runner:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="onnx-validate"></a>

## ONNX 验证

上游示例: [`onnx_validate.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 通过 | 官方验证脚本处理 8 张合成图像。Jittor CPU 提供数据加载与预处理，ONNX Runtime 1.32 在 CPU 上执行推理。ResNet-18 由同一上游提交的 onnx_export.py 在原生 PyTorch 中导出。合成样本用于验证流程。 框架候选 11836ef17 与原生 PyTorch 各自导出同一个检查点，原版验证脚本在 CPUExecutionProvider 上各跑完 CIFAR-10 全部 10,000 张测试图、157 批。Top-1 均为 40.25%，Top-5 均为 89.41%，Jittor 后端回退为 0。作业 195481。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043861677) |
| NVIDIA / CUDA | 阻塞 | 锁定框架导入原版验证脚本时缺少 torch.fx.Tracer。框架候选 11836ef17 导出的 ResNet-18 与原生 PyTorch 导出图均在 RTX 4090 上验证了 CIFAR-10 全部 10,000 张测试图。ONNX Runtime 1.27.0 显式启用 CUDAExecutionProvider 和禁用 CPU 回退，两侧的 7,693 次算子调用均在 CUDA 上执行。预处理输入逐字节一致，Top-1 预测全部一致，所有 logits 最大绝对差为 1.91e-6。作业 195722、195730。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7045951403) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用原生 PyTorch 从同一上游提交的 onnx_export.py 导出 ResNet-18 后，onnx_validate.py 在 ONNX Runtime 1.32 的 CPU 上跑完 8 张合成图像。本机 ONNX Runtime 1.32 未注册 Ascend 执行提供程序。单独验证了同一个 ONNX 文件的 Ascend 推理。ATC 9.0 使用固定输入 1×3×32×32 转成 OM，AscendCL 在一张 910B3 上对一条合成张量执行前向。与 CPU ONNX Runtime 的 1000 个输出比较，最大绝对差为 9.39e-5，Top-5 顺序一致。随后在固定 Jittor 环境运行同一上游验证脚本，用本地包装器把推理调用交给独立进程中的 AscendCL OM，完成 8 张合成图片。相同预处理输入与 CPU ONNX Runtime 比较，8 张图片的 Top-5 顺序全部一致，logit 最大绝对差为 1.06e-4。随后安装 onnxruntime-cann 1.22.1，改用 NumPy 1.26.4 后可导入。固定 Jittor 与 CANN EP 在同一进程初始化时复现 ACL_ERROR_REPEAT_INITIALIZE。原生 PyTorch 对照达到推理阶段，CANN 9.0 的整图模式在 aclgrphBuildInitialize 失败，逐算子模式在首个 Conv 的 aclopCompileAndExecute 失败。官方脚本仍无法通过这个执行提供程序完成 Ascend 验证。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:onnx-validate:cpu`（`python tools/run_upstream_tests.py` 生成）。

<a id="avg-checkpoints"></a>

## 权重平均

上游示例: [`avg_checkpoints.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 固定框架版本的 timm 导入缺少 torch.fx.Tracer。Jittor 组合候选 b64b57b87 的安装包在 AMD EPYC 7543 上两个 ResNet-18 检查点的全部 122 个张量均与 NumPy 平均值一致。 后端回退为 0。Slurm 194668。 |
| NVIDIA / CUDA | 不适用 | 该上游脚本把检查点张量加载到 CPU 并在 CPU 上求平均。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm avg_checkpoints.py: averaged model_best and checkpoint-0 into avg.pth.tar |

运行记录见 [support/results.json](../support/results.json) 中的 `example:avg-checkpoints:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="clean-checkpoint"></a>

## 检查点清理

上游示例: [`clean_checkpoint.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 固定框架版本的 timm 导入缺少 torch.fx.Tracer。Jittor 组合候选 b64b57b87 的安装包在 AMD EPYC 7543 上清理后的 122 个模型张量与输入逐项一致。 后端回退为 0。Slurm 194668。 |
| NVIDIA / CUDA | 不适用 | 该上游脚本将检查点加载到 CPU，仅保留模型权重后重新保存。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm clean_checkpoint.py: stripped and re-hashed last.pth.tar |

运行记录见 [support/results.json](../support/results.json) 中的 `example:clean-checkpoint:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="class-weights"></a>

## 类别权重

上游示例: [`class_weights.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 固定框架版本的 timm 导入缺少 torch.fx.Tracer。Jittor 组合候选 b64b57b87 的安装包在 AMD EPYC 7543 上统计 20 张样本，每个类别两张。 后端回退为 0。Slurm 194668。 |
| NVIDIA / CUDA | 不适用 | 该上游脚本在主机上统计数据集标签并计算类别权重，无 CUDA 执行入口。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm class_weights.py: class-frequency weights for the synthetic ImageFolder |

运行记录见 [support/results.json](../support/results.json) 中的 `example:class-weights:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="sweep"></a>

## 超参扫描

上游示例: [`sweep.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在导入原版 sweep.py 时缺少 torch.fx.Tracer（作业 195748）。集成 Jittor 10ba0dd82 在 RTX 4090 完成 ResNet-18 有效学习率 0.001 和 0.002 的两个试验。每个试验覆盖 CIFAR-10 的 50,000 张训练图与 10,000 张验证图，检查点各有 122 个有限张量，Top-1 分别为 34.69% 和 36.27%，后端回退 0 次。作业 195770。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7046753528) 锁定版加 FX 等移植的候选关闭预热和冷却后，在 RTX 4090 完成两组原版搜索。日志确认有效学习率分别为 0.001 和 0.002，各完成全部 50,000 张 CIFAR-10 训练图的一轮和 10,000 张测试图，Top-1 分别为 35.29% 和 36.85%。检查点各有 122 个有限张量，CUDA 回退 0 次。作业 196229。 [锁定版候选](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7053133013) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | timm sweep.py: planned and ran the two-trial lr grid, results.csv written |

运行记录见 [support/results.json](../support/results.json) 中的 `example:sweep:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="onnx-export"></a>

## ONNX 导出

上游示例: [`onnx_export.py`](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 集成提交 10ba0dd8 的原版导出停在 torch.onnx.TrainingMode。框架候选 11836ef17 从 CIFAR-10 全量训练的 ResNet-18 检查点完成原版 CPU 导出、模型检查和前向对照。对相同权重和输入，Jittor 与原生 PyTorch 两份 ONNX 图在三个输入形状上的 logits 最大绝对差为 4.77e-7。作业 195481。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7043861677) 后续候选使用官方权重完成默认 MobileNetV3 Large 100 的原版 CPU 导出和 FX 前向验证。与原生 PyTorch 导出对照，三种输入形状的 1,000 类 logits 最大绝对差为 1.30e-6。作业 195642。[默认模型验证](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7044557801) |
| NVIDIA / CUDA | 阻塞 | 锁定框架缺少 torch.onnx.TrainingMode。框架候选 11836ef17 的定向测试覆盖 RTX 4090 上已热身的卷积模型及动态输入尺寸，导出结果与 ONNX Runtime 对拍通过，后端回退 0 次。原版 timm 导出脚本的证据记录在 CPU 项。作业 195428。 [验证记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7042441725) 框架候选 11836ef17 加 MobileNetV3 导出修复后，原版 timm 脚本使用官方权重在单张 RTX 4090 上完成 MobileNetV3 Large 100 CUDA 前向和动态尺寸 ONNX 导出。两份图分别在 ONNX Runtime 1.27.0 显式 CUDA 执行，CPU 回退禁用。三种输入形状的 1,000 类 logits 最大绝对差为 1.79e-6，Jittor 执行回退 0 次。作业 197005。 [对拍记录](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7059485923) [框架候选](https://github.com/Jittor/jittor/pull/18232) 作业 197005 的源码包与 #18232 当前提交 1b5fdefb2 的补丁及 1,500 个实现和构建文件逐字节一致。 [评审提交核对](https://github.com/JittorEcosystem/jittor-timm/pull/23#issuecomment-7082828421) Jittor 主线提交 adf3cd45e 在 RTX 4090 上用相同预训练权重重新运行原版 MobileNetV3 Large 100 导出。原生与 Jittor 的导出图均由 ONNX Runtime 1.27.0 在 CUDA 执行，CPU 回退已禁用。三种动态输入尺寸的全部 1,000 类 logits 最大绝对差为 1.79e-6，Jittor 后端回退 0 次。作业 199540。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定 Jittor 版本在单张 Ascend 910B3 上运行固定上游的 onnx_export.py，使用本地 ResNet-18 checkpoint 和 32×32 输入。脚本执行到 torch.onnx.export 时抛出 NotImplementedError，退出码为 1，未生成 ONNX 文件。 |

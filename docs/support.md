# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

先列出上游单测，再列出官方任务。有通过记录的任务排在前面，其次是部分验证的任务。任务名链接到固定提交的上游示例，设备状态链接到验证记录。

当前集成固定使用 [timm v1.0.31](https://github.com/huggingface/pytorch-image-models/tree/d90ea08620e684ade06b61bed382bb4f42767b1d) 和 [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d)。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 项目 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [上游单测](testing.md) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [通过](validation.md#unit-tests)<br>48 个选定测试节点 |
| [模型训练](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py) | [未验证](validation.md#train) | [通过](validation.md#train)<br>选定测试记录 | [不适用](validation.md#train) | [通过](validation.md#train)<br>官方示例记录 |
| [模型验证](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py) | [未验证](validation.md#validate) | [通过](validation.md#validate)<br>选定测试记录 | [不适用](validation.md#validate) | [通过](validation.md#validate)<br>官方示例记录 |
| [模型推理](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py) | [未验证](validation.md#inference) | [通过](validation.md#inference)<br>选定测试记录 | [不适用](validation.md#inference) | [通过](validation.md#inference)<br>官方示例记录 |
| [基准测速](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py) | [未验证](validation.md#benchmark) | [通过](validation.md#benchmark)<br>选定测试记录 | [不适用](validation.md#benchmark) | [通过](validation.md#benchmark)<br>官方示例记录 |
| [批量运行](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py) | [未验证](validation.md#bulk-runner) | [通过](validation.md#bulk-runner)<br>选定测试记录 | [不适用](validation.md#bulk-runner) | [通过](validation.md#bulk-runner)<br>官方示例记录 |
| [ONNX 验证](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py) | [通过](validation.md#onnx-validate)<br>官方示例记录 | [阻塞](validation.md#onnx-validate) | [不适用](validation.md#onnx-validate) | [阻塞](validation.md#onnx-validate) |
| [权重平均](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py) | [未验证](validation.md#avg-checkpoints) | [通过](validation.md#avg-checkpoints)<br>选定测试记录 | [不适用](validation.md#avg-checkpoints) | [通过](validation.md#avg-checkpoints)<br>官方示例记录 |
| [检查点清理](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py) | [未验证](validation.md#clean-checkpoint) | [通过](validation.md#clean-checkpoint)<br>选定测试记录 | [不适用](validation.md#clean-checkpoint) | [通过](validation.md#clean-checkpoint)<br>官方示例记录 |
| [类别权重](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py) | [未验证](validation.md#class-weights) | [通过](validation.md#class-weights)<br>选定测试记录 | [不适用](validation.md#class-weights) | [通过](validation.md#class-weights)<br>官方示例记录 |
| [超参扫描](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py) | [未验证](validation.md#sweep) | [通过](validation.md#sweep)<br>选定测试记录 | [不适用](validation.md#sweep) | [通过](validation.md#sweep)<br>官方示例记录 |
| [ONNX 导出](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py) | [未验证](validation.md#onnx-export) | [阻塞](validation.md#onnx-export) | [不适用](validation.md#onnx-export) | [阻塞](validation.md#onnx-export) |

通过指记录中的选定范围已通过。部分验证表示只覆盖了部分范围。阻塞表示当前条件下无法完成验收。未验证表示尚无验收结论。不适用表示该项不在此设备的验收范围内。

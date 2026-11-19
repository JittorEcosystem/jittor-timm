# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测在前，上游示例按任务顺序列出。点击设备状态查看验证范围、运行记录或阻塞原因。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [已验证](validation.md#unit-tests)<br>48 个选定测试节点 |
| [模型训练](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py) | [未验证](validation.md#train) | [已验证](validation.md#train)<br>1 条运行记录 | [不适用](validation.md#train) | [已验证](validation.md#train)<br>1 条运行记录 |
| [模型验证](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py) | [未验证](validation.md#validate) | [已验证](validation.md#validate)<br>1 条运行记录 | [不适用](validation.md#validate) | [已验证](validation.md#validate)<br>1 条运行记录 |
| [模型推理](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py) | [未验证](validation.md#inference) | [已验证](validation.md#inference)<br>1 条运行记录 | [不适用](validation.md#inference) | [已验证](validation.md#inference)<br>1 条运行记录 |
| [基准测速](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py) | [未验证](validation.md#benchmark) | [已验证](validation.md#benchmark)<br>1 条运行记录 | [不适用](validation.md#benchmark) | [已验证](validation.md#benchmark)<br>1 条运行记录 |
| [批量运行](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py) | [未验证](validation.md#bulk-runner) | [已验证](validation.md#bulk-runner)<br>1 条运行记录 | [不适用](validation.md#bulk-runner) | [已验证](validation.md#bulk-runner)<br>1 条运行记录 |
| [ONNX 导出](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py) | [未验证](validation.md#onnx-export) | [阻塞](validation.md#onnx-export) | [不适用](validation.md#onnx-export) | [阻塞](validation.md#onnx-export) |
| [ONNX 验证](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py) | [已验证](validation.md#onnx-validate)<br>1 条运行记录 | [阻塞](validation.md#onnx-validate) | [不适用](validation.md#onnx-validate) | [阻塞](validation.md#onnx-validate) |
| [权重平均](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py) | [未验证](validation.md#avg-checkpoints) | [已验证](validation.md#avg-checkpoints)<br>1 条运行记录 | [不适用](validation.md#avg-checkpoints) | [已验证](validation.md#avg-checkpoints)<br>1 条运行记录 |
| [检查点清理](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py) | [未验证](validation.md#clean-checkpoint) | [已验证](validation.md#clean-checkpoint)<br>1 条运行记录 | [不适用](validation.md#clean-checkpoint) | [已验证](validation.md#clean-checkpoint)<br>1 条运行记录 |
| [类别权重](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py) | [未验证](validation.md#class-weights) | [已验证](validation.md#class-weights)<br>1 条运行记录 | [不适用](validation.md#class-weights) | [已验证](validation.md#class-weights)<br>1 条运行记录 |
| [超参扫描](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py) | [未验证](validation.md#sweep) | [已验证](validation.md#sweep)<br>1 条运行记录 | [不适用](validation.md#sweep) | [已验证](validation.md#sweep)<br>1 条运行记录 |

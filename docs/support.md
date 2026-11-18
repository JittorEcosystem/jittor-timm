# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测优先；其余按常用核心任务排序。状态是声明的支持边界，只有在绑定当前 pin 的真实执行记录之后才会变成已验证。

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | 已验证 | 未验证 | 未验证 | 未验证 |
| [模型训练](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/train.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [模型验证](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/validate.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [模型推理](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/inference.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [基准测速](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/benchmark.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [批量运行](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/bulk_runner.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [ONNX 导出](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_export.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [ONNX 验证](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/onnx_validate.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [权重平均](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/avg_checkpoints.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [检查点清理](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/clean_checkpoint.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [类别权重](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/class_weights.py) | 未验证 | 未验证 | 不适用 | 未验证 |
| [超参扫描](https://github.com/huggingface/pytorch-image-models/blob/d90ea08620e684ade06b61bed382bb4f42767b1d/sweep.py) | 未验证 | 未验证 | 不适用 | 未验证 |

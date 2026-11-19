# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`f0e8625527aa39b62280ba936ada1c791ac2158d`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 在 `https://github.com/huggingface/pytorch-image-models` 按固定提交 `d90ea08620e684ade06b61bed382bb4f42767b1d` 取上游 checkout；
3. 先用 `python examples/minimal.py` 确认接入；再在上游 checkout 内按示例自身文档
   运行官方示例（任务与入口见[功能与芯片支持](support.md)）；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：模型库覆盖面广，能一次性把 conv/attention/norm 的算子组合压满。

本 checkout 尚未做过设备验证，命令以上游文档为准。

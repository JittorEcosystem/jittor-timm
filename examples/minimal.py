"""本仓最小接入示例：用 timm 官方 API 建模型并前向。

任务与验收范围见 support/tasks.json；本文件只是接入冒烟，未在设备上验证。
"""
import jittor as jt
import timm

model = timm.create_model("resnet18", pretrained=False, num_classes=10)
print(tuple(model(jt.randn((1, 3, 64, 64))).shape))

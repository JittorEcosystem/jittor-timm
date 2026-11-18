"""Build a random-weight resnet18 with timm and run one forward."""
import jittor as jt
import timm

model = timm.create_model("resnet18", pretrained=False, num_classes=10)
print(tuple(model(jt.randn((1, 3, 64, 64))).shape))

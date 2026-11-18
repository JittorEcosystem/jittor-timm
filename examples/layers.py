"""Run one timm MLP block on a Jittor batch."""
import jittor as jt
from timm.layers import Mlp

mlp = Mlp(in_features=32, hidden_features=64, out_features=32)
print(tuple(mlp(jt.randn((2, 8, 32))).shape))

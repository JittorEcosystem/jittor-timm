"""What this integration is pinned against."""

import json
import pathlib

PACKAGE = "jittor-timm"
MODULE = "jittor_timm"
VERSION = "2.0.0.dev1"

FRAMEWORK_REPOSITORY = "https://github.com/Jittor/jittor"
FRAMEWORK_COMMIT = "0a23c2410cf3571e15200466b4caf4019f90d8cf"
FRAMEWORK_VERSION = "2.0.2"
REQUIRED_FRAMEWORK_CAPABILITY = "backend_compute_stream_acquire"

UPSTREAM_PACKAGE = "timm"
UPSTREAM_REPOSITORY = "https://github.com/huggingface/pytorch-image-models"
UPSTREAM_VERSION = "v1.0.31"
UPSTREAM_COMMIT = "d90ea08620e684ade06b61bed382bb4f42767b1d"


def compatibility():
    path = pathlib.Path(__file__).resolve().parents[1] / "compatibility.json"
    return json.loads(path.read_text(encoding="utf-8"))


def describe_versions():
    return {
        "framework": FRAMEWORK_VERSION,
        "framework_commit": FRAMEWORK_COMMIT,
        "upstream": UPSTREAM_VERSION,
        "upstream_commit": UPSTREAM_COMMIT,
    }

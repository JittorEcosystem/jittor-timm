# Quickstart

1. Install Jittor `2.0.2` (`0a23c2410cf3571e15200466b4caf4019f90d8cf`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Install upstream `timm` at `https://github.com/huggingface/pytorch-image-models` @ `d90ea08620e684ade06b61bed382bb4f42767b1d`;
3. Keep using the official API; no runtime patch from this repository is involved;
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: A broad model zoo that exercises conv/attention/norm operator combinations in one sweep.

This checkout has not been validated on a device; commands follow the upstream
documentation.

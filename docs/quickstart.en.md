# Quickstart

1. Install Jittor `2.0.2` (`c5af1af9581669669cc2dce5965cd7367d486274`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Check out upstream `https://github.com/huggingface/pytorch-image-models` at the pinned commit `d90ea08620e684ade06b61bed382bb4f42767b1d`;
3. Confirm the integration with `python examples/minimal.py`, then run the official
   examples inside that checkout as their own documentation says (task list and entry
   points on the [support page](support.en.md));
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: A broad model zoo that exercises conv/attention/norm operator combinations in one sweep.

This checkout has not been validated on a device; commands follow the upstream
documentation.

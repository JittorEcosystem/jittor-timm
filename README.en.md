# Jittor timm

[English](README.md) · [Documentation](docs/index.en.md)

A **Jittor + jittor-compat** integration for the pinned **timm**. After installing
and enabling the Jittor front end, keep using the official API within the declared
support boundary; this repository owns the integration boundary and the evidence, and
modifies no upstream code.

## Versions and status

| Component | Pinned version |
|---|---|
| timm | v1.0.31 / `d90ea086` |
| Jittor core | 2.0.2 / `0a23c241` |
| jittor-compat | 2.0.2 / `0a23c241` |
| This adapter | 2.0.0.dev1 (development) |

**10 host contracts and tooling tests** pass (pin agreement, task/scope
model, documentation rendering and packaging); `support/tasks.json` registers
3 **official upstream examples at the pinned commit** (paths and entry points
on the [support page](docs/support.en.md)), but this checkout has **not been validated on
a device** — CPU, CUDA, ROCm and Ascend carry no execution record. The support table
declares the boundary only; any usability claim needs a real run as
`docs/development.md` requires.

## Getting started

1. Build a standalone Jittor environment and enable compat as in [Quickstart](docs/quickstart.en.md).
2. Run the official examples in an upstream checkout at the pinned commit `d90ea086`;
   the task list and links are on the [support page](docs/support.en.md).
3. Once the boundary is clear, measure the common tasks as in [Benchmarks](docs/benchmarks.en.md).

## Documentation

| I want to | Entry |
|---|---|
| install and run it once | [Quickstart](docs/quickstart.en.md) |
| check whether a feature or chip is supported | [Support](docs/support.en.md) |
| see the selected configuration and its evidence | [Validation](docs/validation.en.md) |
| run the tests and see the current acceptance | [Testing](docs/testing.en.md) |
| compare latency and throughput | [Benchmarks](docs/benchmarks.en.md) |
| upgrade the adapter or create another library's | [Development](docs/development.en.md) |

## Layout

```text
jittor_timm/   the timm adapter code and the pin
upstream/             the pinned source, example inventory, official test snapshot and selections
tests/                adapter tests
examples/             the repository's minimal integration example
support/              the support declaration, task map and current evidence
tools/                tests, support-page rendering, packaging check
docs/                 user and maintainer documentation
```

Tasks point at official upstream examples; no example code is copied into this
repository. The integration code and its tests stay here. Every downstream project
keeps its own repository; general compute fixes go back to Jittor and Torch semantics
go back to compat.

[License](LICENSE.txt) · [Official timm](https://github.com/huggingface/pytorch-image-models)

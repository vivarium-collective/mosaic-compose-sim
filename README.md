# mosaic-compose-sim

[![CI](https://github.com/vivarium-collective/mosaic-compose-sim/actions/workflows/ci.yml/badge.svg)](https://github.com/vivarium-collective/mosaic-compose-sim/actions/workflows/ci.yml)

The **simulator** (composition layer) for [mosaic-compose](https://github.com/vivarium-collective/mosaic-compose) —
MOSAIC couples metabolic (dynamic-FBA), microbiome-community (generalized
Lotka-Volterra), PKPD, and agent-based models through hormone homeostasis.
Extracted into its own repository so studies can pin a specific version for
reproducibility and so the composites can be reused by remote runners.

It installs as the **`mosaic_compose`** package (name unchanged on purpose, so
study `composite:` dotted paths and `local:<ClassName>` visualization addresses
resolve without edits).

> **What this package is:** unlike a physics engine, MOSAIC owns almost no
> Process classes of its own — it is **composition glue + inline Antimony/SBML
> models + visualizations** that wire *other* simulators (`viva-cobra`,
> `viva-tellurium`, `viva-munk`) into coupled studies. That is precisely why it
> needs its own home: the couplings are cross-simulator and belong to no single
> upstream sim.

## What it provides

- **Composites** (`composites/`): `mosaic_dfba_lactobacillus`,
  `mosaic_dfba_coculture`, `mosaic_glv_vaginal`, `mosaic_estrogen_enterohepatic`,
  `mosaic_amine_crossfeeding`, `mosaic_onecarbon_cycle`, `mosaic_biofilm_colony`.
- **Visualizations** (`visualizations/`): the 8 `local:<ClassName>` figures.
- **Inline models + data** (`data/`): e.g. the Reed-2004 SBML.

## Install

```bash
# core (dFBA arm via viva-cobra)
pip install "mosaic-compose-sim @ git+https://github.com/vivarium-collective/mosaic-compose-sim.git@0.1.0"
# with the ODE (viva-tellurium, py>=3.12) + ABM (viva-munk) arms:
#   pip install "mosaic-compose-sim[foundations] @ git+…@0.1.0"
```

## Core is framework-free

`import mosaic_compose` pulls no `vivarium-workbench`, `viva-discovery-engine`, or
`viva-superpowers`. Each composite's backing simulator is imported behind a
`try/except` guard, so a core install imports fine and simply skips any composite
whose backing sim is absent. CI asserts the import pulls zero framework.

## Provenance

Extracted from `mosaic-compose` with `git filter-repo` (package + tests, full
history preserved). The investigation repo depends on this package pinned by git
tag and records the pin in every `study.yaml` (`simulator: {package, ref,
registry}`).

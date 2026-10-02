# NepDevKit Architecture

NepDevKit uses a **Single Source of Truth** monorepo layout so that Nepal-specific datasets and business rules stay consistent across JavaScript/TypeScript, React, Python, and Dart/Flutter.

## Layers

1. **Data (`data/`):** Canonical JSON files for BS calendar tables, administrative divisions, telecom prefixes, bank metadata, and unit conversion factors.
2. **Generators (`scripts/`):** Python scripts that validate raw datasets and emit typed, zero-I/O lookup tables into target language packages.
3. **Core Packages (`packages/js`, `packages/python`, `packages/dart`):** Idiomatic, dependency-light implementations per ecosystem.
4. **UI Packages (`packages/react`):** Accessible components built on top of `@nepdevkit/core`.

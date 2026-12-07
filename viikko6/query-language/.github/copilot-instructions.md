# Query Language Workspace Guidelines

## Project Overview

- This is a small Python 3.14 exercise project for building composable NHL player matchers.
- Source modules live directly in `src/`; there is no package directory or `src/__init__.py`.
- Keep changes small and aligned with the current flat-module structure.

## Architecture

- `src/player.py` defines the `Player` data model and computed `points` property.
- `src/player_reader.py` loads player records from a URL and converts each line into a `Player`.
- `src/matchers.py` contains matcher classes exposing `test(player)`.
- `src/query_builder.py` provides immutable fluent builder methods that add matcher objects.
- `src/statistics.py` provides search, team, sorting, and matcher-filter operations.
- `src/index.py` is the runnable example and entry point.

## Build and Run

- Use Python 3.14 or newer as required by `pyproject.toml`.
- Run the application from the workspace root with `python src/index.py`.
- The entry point requires network access to load NHL player data.
- No test framework or test command is currently configured; do not claim tests pass unless they have been run.

## Python Conventions

- Follow the existing simple class-based style and avoid introducing a large framework or dependency for small changes.
- Preserve module imports that work from `src`, for example `from statistics import Statistics`.
- Give matcher classes a `test(self, player)` instance method and return booleans.
- Keep `QueryBuilder` fluent methods immutable: each method should return a new `QueryBuilder` containing an expanded matcher tuple.
- Preserve dynamic attribute matching through `getattr(player, attr)` for `HasAtLeast` and `HasFewerThan`.
- Add type annotations only when they improve this small codebase; the existing modules generally do not use them.

## Data and Known Pitfalls

- Player text data is semicolon-separated; goals and assists are read from fields 3 and 4 (zero-based indexes).
- Preserve `Player.points` as `goals + assists`.
- `All.test` currently has an invalid method signature; instance use requires `def test(self, player)`.
- Do not assume local fixtures exist; `PlayerReader` normally performs a network request.

## Code Reuse and Duplication-Avoidance

- When making code changes, reuse existing functions and abstractions first; do not reimplement existing behavior or introduce repetitive code.

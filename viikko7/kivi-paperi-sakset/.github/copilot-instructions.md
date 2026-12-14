# Project Guidelines

## Architecture

- This is a small Python 3.14 console application; run it through uv with `uv run python src/index.py`.
- `src/index.py` implements the text menu and application loop.
- `src/pelitehdas.py` creates game variants with the factory pattern: human vs. human, basic AI, or improved AI.
- `src/kivipaperisakset.py` is the Template Method base class for a game round loop.
- Subclasses live in `src/kps_*.py`; `src/tuomari.py` tracks moves and scores, while `src/tekoaly.py` and `src/tekoaly_parannettu.py` implement AI behavior.

## Code Style

- Keep the existing Finnish identifiers and user-facing messages unless a task explicitly requires otherwise.
- Follow the project's existing flat module style; there is no package `__init__.py` and modules are imported by name from `src`.
- Keep classes and private template hooks in the established PascalCase/camelCase and `_`-prefixed style.
- Preserve three valid moves only: `k`, `p`, and `s`.

## Build and Test

- This is a uv project. Use `uv` for environment and command execution, including `uv sync` when dependencies or the lockfile need to be established and `uv run python src/index.py` to run the application.
- The project currently declares no dependencies, build backend, test framework, or test directory.
- Do not add dependencies or invent test commands unless the task requires or introduces them.
- Before finishing changes, run the application or relevant small Python checks through uv when practical, and report that no automated tests exist if none were added.

## Conventions

- Reuse existing classes and modules wherever possible. Make focused changes to the nearest existing implementation instead of duplicating or replacing it.
- Do not reimplement existing game logic. Preserve `PeliTehdas`, `KiviPaperiSakset`, `Tuomari`, and the AI classes; extend them through their established interfaces and hooks.
- Use `PeliTehdas.luo_peli()` to construct game variants; it currently returns `None` for unknown keys.
- Extend game behavior through `_start_game()`, `_toisen_siirto()`, and `_after_round()` in subclasses rather than changing the base loop unnecessarily.
- Remember that `pelaa()` reads the next pair of moves before `_after_round()` and only evaluates validity afterward.
- Keep AI state updates and scoring behavior aligned with completed rounds; do not assume `_after_round()` receives moves for the just-recorded round.
- If a task introduces a server or networked interface, do not use port 5000 on macOS because that port is reserved there. Port 5000 may be used on other operating systems, subject to availability.

## Agent Workflow and Tool Usage

Start by inspecting only the files directly relevant to the task. Expand the investigation only when necessary.

Prefer straightforward, minimal terminal commands. Avoid unnecessarily complex PowerShell scripts, command chaining, nested commands, or elaborate output processing.

Do not use shell commands to inspect or manipulate files when a simpler approach is available.

Do not repeatedly inspect files or rerun commands whose results have not changed.

Make focused changes. Do not refactor unrelated code or introduce abstractions unless explicitly needed.

Do not run the interactive application (uv run python src/index.py) unless the task specifically requires runtime verification.

Prefer static inspection and small, targeted Python checks when they are sufficient.

Do not create temporary scripts, files, or test infrastructure just to verify trivial changes.

If a command takes unexpectedly long, investigate why rather than repeatedly running variations of it.

Before finishing, briefly report what changed, what verification was performed, and any limitations.
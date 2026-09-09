# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] — 2026-09-09

This is a **repair release**. The published repository shipped a library that worked, but the
actual *AI-agent skill* it advertised was never committed to git, and the documentation did not
match the real APIs. This release makes the skill work end-to-end out of the box.

### Fixed

- **`.gitignore` — root cause of the broken skill**
  - Removed the blanket `.claude/` exclusion rule. Because of this single line, the entire
    `.claude/skills/persian-font-use-skill/` folder (SKILL.md, data CSVs, search engine,
    references) had never been committed — anyone cloning the repo got a library, not a skill.
  - Removed stray Markdown code fences (` ``` `) that corrupted the first and last lines of the file.
  - The folder is now committed; only `.claude/settings.local.json` is ignored (local-only settings).

- **`README.md` — documentation errors**
  - Corrected `fontSkill.getCSS(...)` → `generateCSS(...)` (the method that actually exists).
  - Restored the corrupted **"For Claude Code"** section (missing heading + broken code fence made
    the whole section render incorrectly).
  - Fixed Python examples that used keyword arguments the implementation never accepted
    (`recommend(use_case=..., license_type=...)` used to raise `TypeError`). The README now
    documents **both** supported calling styles: keyword-arguments and the dict/options style.
  - Replaced all `YOUR_USERNAME` placeholders with the real repository URLs.

- **`package.json` — metadata**
  - `repository`, `bugs`, and `homepage` now point to `bazidasi/persian-font-ui-skill`
    (previously `YOUR_USERNAME/persian-font-use-skill`).
  - `npm test` now runs the JavaScript suite **and** the Python search-engine suite.

- **JavaScript — `getPerformanceTips()` crash**
  - The method called `font.generateCSS(...)` on a plain data object, which has no such method,
    producing a `TypeError` whenever a Google-Fonts-hosted font was analyzed. It now calls the
    internal `_generateGoogleFontsCSS()` helper.

- **Python — incomplete font database**
  - `FONT_DATABASE` contained only **10 of the 25** advertised fonts. It has been regenerated
    from the JavaScript implementation (the source of truth) and now contains all **25 fonts
    with identical names and metadata** across both implementations.

### Added

- **The missing AI-agent skill folder** — `.claude/skills/persian-font-use-skill/`:
  - `SKILL.md` — skill manifest (YAML frontmatter, description, agent workflow).
  - `scripts/search.py` — BM25 + regex hybrid search engine with four modes
    (query, auto-domain recommendation, use-case recommendation, CSS generation) and
    `--json` / `--full` flags. The command documented in `CLAUDE.md` now actually works.
  - `data/fonts.csv` (25 fonts), `data/use-cases.csv` (12 patterns),
    `data/integration.csv` (6 methods), `data/performance.csv` (10 techniques),
    `data/licenses.csv` (9 license types) — all generated from the font database.
  - `references/quick-reference.md` — condensed cheat sheet for agents.

- **Python API compatibility layer**
  - `recommend()`, `generate_css()`, `check_license()`, `get_performance_tips()` and friends now
    accept the documented keyword-argument style **as well as** the original dict style, with
    `snake_case` → `camelCase` alias mapping (e.g. `use_case` → `useCase`,
    `license_type='free'` → `license='open-source'`).

- **Variable-font CSS generation** — `method: 'variable'` (plus a `fontsource-npm` alias) in both
  the JavaScript and Python implementations, producing single-file `wght@100..900` imports for
  fonts that support it.

- **`examples/` directory** — runnable `example.js` and `example.py` demonstrating the full
  workflow (recommendation → license check → CSS generation). The `files` field in
  `package.json` referenced this folder, but it did not exist until now.

- **`tests/test_search.py`** — 16 tests covering every search-CLI mode, the JSON contract,
  exact-font-name routing, and the zero-result behavior (works with `pytest` and standalone).

- **Persian documentation** — `README.fa.md`, a complete Persian translation of this README,
  with language-switcher links on both documents.

- **`CHANGELOG.md`** — this file.

### Verified

| Suite | Command | Result |
|-------|---------|--------|
| JavaScript library | `node tests/test.js` | **18 / 18 passing** |
| Search CLI | `python3 tests/test_search.py` | **16 / 16 passing** |
| Python API smoke tests | `examples/example.py` | **passing** |
| JS examples | `node examples/example.js` | **passing** |
| JS ↔ Python DB parity | generated comparison | **25 / 25 identical** |

## [1.0.0] — Initial release

- Initial public release of the **Persian Font Use Skill**: a searchable database of 25 Persian
  fonts with recommendation, CSS generation, license checking, performance tips, and bilingual
  pairing APIs for JavaScript and Python.
- Known issues (all resolved in [1.1.0]): missing skill folder, incomplete Python font database,
  README/package metadata errors, `getPerformanceTips()` crash.

[1.1.0]: https://github.com/bazidasi/persian-font-ui-skill/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/bazidasi/persian-font-ui-skill/releases/tag/v1.0.0

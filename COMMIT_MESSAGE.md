# PR-Ready Commit Message

> **Suggested PR title:** `fix: restore missing skill folder, sync Python DB to 25 fonts, correct docs & APIs`
>
> **Suggested branch name:** `fix/skill-folder-and-docs`
>
> Apply with:
> `git commit -F COMMIT_MESSAGE.md`
> (or copy the block below into `git commit` / the PR description field)

---

```text
fix: restore missing skill folder, sync Python DB to 25 fonts, correct docs & APIs

The repository advertised a ready-to-use AI-agent skill, but cloning it produced
a broken package: .gitignore contained a blanket `.claude/` rule, so the entire
.claude/skills/persian-font-use-skill/ folder (SKILL.md, data CSVs, search
engine, references) was never committed. On top of that, the README documented
APIs that do not exist, and the Python implementation shipped only 10 of the
25 advertised fonts. This commit makes the skill work end-to-end out of the box.

Fixed
-----
- .gitignore: remove the blanket `.claude/` exclusion (root cause of the missing
  skill folder) and stray Markdown fences; ignore only
  .claude/settings.local.json; add node_modules/
- README.md: getCSS() -> generateCSS(); restore corrupted "For Claude Code"
  section (missing heading + broken fence); document both Python calling
  styles (keyword args + dict options); replace YOUR_USERNAME placeholders
- package.json: point repository/bugs/homepage at bazidasi/persian-font-ui-skill;
  `npm test` now runs the JS suite and the Python search suite
- JS: getPerformanceTips() no longer crashes with TypeError - it called
  font.generateCSS() on a plain data object; now uses _generateGoogleFontsCSS()
- Python: FONT_DATABASE regenerated from the JS source of truth
  (10 -> 25 fonts, identical names and metadata)

Added
-----
- .claude/skills/persian-font-use-skill/: SKILL.md, scripts/search.py
  (BM25 + regex engine with query / recommendation / CSS-generation modes and
  --json/--full flags), data/{fonts,use-cases,integration,performance,licenses}.csv,
  references/quick-reference.md - the command documented in CLAUDE.md now works
- Python API compatibility layer: recommend()/generate_css()/check_license()/
  get_performance_tips() accept both documented keyword args and dict options,
  with snake_case -> camelCase aliasing and 'free' -> 'open-source' mapping
- Variable-font CSS method ('variable') + 'fontsource-npm' alias in both
  implementations
- examples/example.js and examples/example.py (the package.json `files` field
  referenced examples/ but it did not exist)
- tests/test_search.py: 16 tests covering all search-CLI modes and contracts
- README.fa.md: complete Persian translation with language-switcher links
- CHANGELOG.md (Keep-a-Changelog format)

Verification
------------
- node tests/test.js               18/18 pass
- python3 tests/test_search.py     16/16 pass
- examples/example.js|.py          run cleanly
- JS <-> Python DB parity          25/25 fonts identical
```

---

### Notes for the reviewer

- The biggest diff is `src/persian_font_skill.py` (+~400 lines): most of it is the regenerated
  25-font `FONT_DATABASE` and the keyword-argument compatibility layer. No dict-style behavior
  changed, so existing callers are unaffected.
- `.claude/` files are **intentionally tracked** from now on. `.gitignore` was the reason they
  were missing; only `.claude/settings.local.json` remains ignored.
- All new data CSVs are generated from the JavaScript `FONT_DATABASE` (single source of truth),
  so the two implementations cannot drift apart silently.
- Suggested release: tag `v1.1.0` (see `CHANGELOG.md`).

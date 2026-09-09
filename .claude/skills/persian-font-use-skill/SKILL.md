---
name: persian-font-use-skill
description: Persian (Farsi) typography intelligence for AI coding agents. Use when selecting Persian fonts for a project, generating @font-face or Google Fonts integration CSS, optimizing Persian web-font loading, or verifying Persian font licenses (OFL, IRANSans commercial, legacy B-series). Triggers on Persian/Farsi typography, RTL font setup, Vazirmatn/IRANSans/Amiri/Nastaliq questions.
---

# Persian Font Use Skill

Searchable local knowledge base of **25 Persian fonts**, **12 use-case patterns**,
**6 CSS integration methods**, **10 performance techniques**, and **9 license types**.

## Search Command

```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "<query>" [--domain <domain>] [-n <max_results>]
```

**Domains:**
- `fonts` - Font database (25 Persian fonts)
- `use-cases` - Use case patterns (12 patterns)
- `integration` - CSS/HTML integration snippets (6 methods)
- `performance` - Web font optimization tips (10 techniques)
- `licenses` - License information (9 types)

**Font recommendation mode:**
```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --font-recommendation --use-case "<use_case>" [--style "<style>"] [--license "<free|commercial>"]
```

**CSS generation mode:**
```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --generate-css --font "<font_name>" --method "<google-fonts|jsdelivr|self-hosted|fontsource-npm|variable>"
```

**Output options:**
```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "<query>" --json  # JSON output
python3 .claude/skills/persian-font-use-skill/scripts/search.py "<query>" --full  # No truncation
```

## Architecture

```
.claude/skills/persian-font-use-skill/   # Source of Truth
├── SKILL.md                              # Hand-authored skill definition
├── data/                                 # Canonical CSV databases
│   ├── fonts.csv                         # 25 Persian fonts
│   ├── use-cases.csv                     # 12 use case patterns
│   ├── integration.csv                   # 6 CSS integration methods
│   ├── performance.csv                   # 10 optimization techniques
│   └── licenses.csv                      # 9 license types
├── scripts/
│   └── search.py                         # BM25 + regex hybrid search engine
└── references/
    └── quick-reference.md                # Quick reference tables

src/                                      # JavaScript/Python implementations
├── persian-font-skill.js                 # JavaScript/TypeScript version
└── persian_font_skill.py                 # Python version

tests/                                    # Test suite (node tests/test.js, pytest tests/)
examples/                                 # Example usage
```

The search engine uses BM25 ranking combined with regex matching. Domain
auto-detection is available when `--domain` is omitted; JSON output reports
`runner_up_domain` for re-querying when auto-detection misroutes.

## Prerequisites

Python 3.x (no external dependencies required)

**Note:** On Windows, use `python` instead of `python3`.

## Workflow

### Step 1: Analyze User Requirements

Extract from the user request:
- **Project type**: Web app, mobile app, landing page, dashboard, e-commerce, blog, portfolio
- **Target audience**: General users, corporate, children, literary/academic, Iranian market
- **Style keywords**: Modern, minimal, traditional, playful, corporate, elegant, bold
- **Technical constraints**: Google Fonts allowed?, bundler?, CSP restrictions, variable font support
- **License requirements**: Open-source only, commercial OK, attribution OK?

### Step 2: Get Font Recommendations

**For use case-based recommendations:**
```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --font-recommendation --use-case "dashboard" --style "modern"
```

**For specific font lookup:**
```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "Vazirmatn" --domain fonts
```

**For use case patterns:**
```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "modern web UI dashboard" --domain use-cases
```

### Step 3: Generate CSS Integration

Always generate ready-to-use CSS after font selection:

```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --generate-css --font "Vazirmatn" --method "google-fonts"
```

**Available methods:**
| Method | Best For | Setup Time | Performance |
|--------|----------|------------|-------------|
| `google-fonts` | Most projects, fastest setup | 1 min | Excellent (CDN + subsetting) |
| `jsdelivr` | Avoiding Google, GitHub fonts | 2 min | Very Good |
| `self-hosted` | Strict CSP, full control | 10 min | Best (no external requests) |
| `fontsource-npm` | React/Vue/Angular bundlers | 3 min | Excellent (tree-shakeable) |
| `variable` | Modern browsers, fine-tuned typography | 1 min | Best (single file, 60% smaller) |

### Step 4: Check Performance Optimizations

```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "font loading optimize" --domain performance
```

**Critical optimizations (always apply):**
1. `font-display: swap` - Prevents invisible text (FOIT)
2. Preconnect to CDN - Reduces DNS lookup by 100-500ms
3. WOFF2 format - 25-30% smaller than WOFF
4. Subset fonts - Reduces size by 40-60%

### Step 5: Verify License Compliance

```bash
python3 .claude/skills/persian-font-use-skill/scripts/search.py "commercial" --domain licenses
```

**License quick reference:**
| License | Fonts | Commercial Use | Attribution |
|---------|-------|----------------|-------------|
| SIL OFL | Vazirmatn, Sahel, Estedad, Amiri, Lalezar, Noto family | Yes | No (unless modified) |
| Commercial | IRANSans, IRANSansX, Tahrir LT, Nazanin LT | Paid | Check terms |
| Legacy Free | Nazanin, Lotus, Titr, Yekan | Personal typically | Verify per source |

## If a Search Returns 0 Results

Do not fabricate output. Instead:
1. Retry once with broader or differently-worded keywords
2. If still empty, fall back to general defaults and say explicitly that no database match was found
3. Never present a 0-result search as if it returned data

**Fallback recommendations:**
- **Default modern UI**: Vazirmatn (9 weights, variable, OFL)
- **Default reading**: Amiri (classical Naskh, OFL)
- **Default headlines**: Lalezar (vintage poster style, OFL)

## Example Workflow

**User request:** "Make a Persian dashboard homepage."

```bash
# Step 2: Get font recommendations for dashboard
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --font-recommendation --use-case "dashboard" --style "modern"

# Step 2b: Search use case patterns
python3 .claude/skills/persian-font-use-skill/scripts/search.py "modern web UI dashboard" --domain use-cases

# Step 3: Generate CSS for recommended font
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --generate-css --font "Vazirmatn" --method "google-fonts"

# Step 4: Get performance tips
python3 .claude/skills/persian-font-use-skill/scripts/search.py "font loading optimize" --domain performance -n 3
```

Then synthesize recommendations and implement with proper CSS, HTML preload
links, and performance optimizations.

## Tips for Better Results

- **Combine criteria**: `--use-case "dashboard"` + `--license "free"` for open-source corporate UI
- **Try different phrasings**: "body text" -> "reading" -> "long-form" for serif recommendations
- **Specify method**: Always pass `--method` explicitly for CSS generation
- **Check runner-up domain**: Auto-detection may misroute; check `runner_up_domain` in JSON output

| Problem | What to Do |
|---------|------------|
| Can't decide on font | Run `--font-recommendation --use-case "<your_use_case>"` |
| Need CSS fast | Run `--generate-css --font "Vazirmatn" --method "google-fonts"` |
| Performance concerns | `--domain performance "swap preconnect woff2"` |
| License uncertainty | `--domain licenses "OFL commercial"` |
| Farsi digits needed | Search `--domain fonts "Sahel-FD"` |
| Variable fonts wanted | Search `--domain fonts "variable"` or use `--method "variable"` |

## Before Delivering Persian UI

Run through this checklist:

1. **Font selected** matches use case (UI -> sans-serif, reading -> serif/naskh)
2. **CSS generated** with correct method for project stack
3. **Performance optimized**: `font-display: swap`, preconnect, WOFF2
4. **License verified**: Commercial use OK, attribution noted if required
5. **Fallback stack**: `font-family: 'Vazirmatn', 'Tahoma', 'Arial', sans-serif`
6. **RTL support**: `dir="rtl"` and proper Unicode handling
7. **Weight variety**: At least Regular (400) and Bold (700) loaded
8. **Variable font considered**: If modern browser support available

## Key Observations

1. **Vazirmatn is the clear default** for new Persian projects - 9 weights, variable support, OFL license, Google Fonts CDN
2. **IRANSans dominates the Iranian commercial market** - paid license from Fontiran, benchmark for corporate work
3. **Google Noto family provides reliable fallbacks** - Noto Sans Arabic (UI), Noto Naskh Arabic (reading), Noto Kufi Arabic (headings)
4. **Rastikerdar's open-source portfolio** bootstrapped modern Persian typography - many archived but foundational
5. **Nasta'liq serves a distinct niche** - IranNastaliq and Gulzar for poetry, literary, decorative uses
6. **Legacy Borna Rayaneh fonts** remain culturally embedded - verify commercial licensing per source

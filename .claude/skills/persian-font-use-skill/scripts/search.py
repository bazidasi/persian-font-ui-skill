#!/usr/bin/env python3
"""Persian Font Use Skill - BM25 + regex hybrid search engine.

Usage:
  # 1. Keyword search across knowledge domains
  search.py "<query>" [--domain fonts|use-cases|integration|performance|licenses]
            [-n <max_results>] [--json] [--full]

  # 2. Font recommendation mode
  search.py "" --font-recommendation --use-case "<use_case>" [--style "<style>"]
               [--license "<free|commercial>"] [--json]

  # 3. CSS generation mode
  search.py "" --generate-css --font "<font_name>"
               --method "<google-fonts|jsdelivr|self-hosted|fontsource-npm|variable>" [--json]

Output contract (see CLAUDE.md):
  - When a search returns 0 results the engine prints an explicit
    "0 results" notice and exits with code 1. It never fabricates data.
  - JSON mode always reports the matched "domain" and the "runner_up_domain"
    so callers can re-query when auto-detection misroutes.
"""

import argparse
import csv
import json
import math
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SKILL_DIR / "data"

DOMAIN_FILES = {
    "fonts": "fonts.csv",
    "use-cases": "use-cases.csv",
    "integration": "integration.csv",
    "performance": "performance.csv",
    "licenses": "licenses.csv",
}

# Weight of each field when indexing (title-ish fields matter more)
FIELD_WEIGHTS = {
    "name": 3.0, "use_case": 3.0, "method": 3.0, "technique": 3.0,
    "license_type": 3.0, "title": 2.0, "css_family": 2.0, "category": 2.0,
    "best_for": 2.0, "impact": 2.0, "fonts": 1.5, "alternatives": 1.5,
    "primary_font": 2.0, "project_type": 1.5, "notes": 1.0, "style": 1.0,
}


# --------------------------------------------------------------------------
# Data loading
# --------------------------------------------------------------------------
def load_domain(domain):
    path = DATA_DIR / DOMAIN_FILES[domain]
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for i, row in enumerate(rows):
        row["_id"] = i
        row["_domain"] = domain
    return rows


def weighted_text(row, domain):
    """Concatenate a row's searchable text, repeating high-weight fields."""
    parts = []
    for key, value in row.items():
        if key.startswith("_") or not value:
            continue
        weight = FIELD_WEIGHTS.get(key, 1.0)
        repeats = 1
        if weight >= 3.0:
            repeats = 3
        elif weight >= 2.0:
            repeats = 2
        parts.extend([value] * repeats)
        # also index snake_case keys as words so 'use_case' queries hit
        parts.append(key.replace("-", " "))
    return " ".join(parts)


# --------------------------------------------------------------------------
# BM25
# --------------------------------------------------------------------------
def tokenize(text):
    return re.findall(r"[a-z0-9\u0600-\u06FF]+", text.lower())


class BM25:
    """Okapi BM25 over a list of tokenized documents."""

    def __init__(self, documents, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.docs = [tokenize(d) for d in documents]
        self.N = len(self.docs)
        self.avgdl = (sum(len(t) for t in self.docs) / self.N) if self.N else 0.0
        self.df = {}
        self.tfs = []
        for tokens in self.docs:
            tf = {}
            for tok in tokens:
                tf[tok] = tf.get(tok, 0) + 1
            self.tfs.append(tf)
            for tok in tf:
                self.df[tok] = self.df.get(tok, 0) + 1

    def _idf(self, term):
        n = self.df.get(term, 0)
        return math.log((self.N - n + 0.5) / (n + 0.5) + 1.0)

    def score(self, query_tokens, index):
        if not self.avgdl:
            return 0.0
        tokens = self.docs[index]
        tf = self.tfs[index]
        dl = len(tokens)
        total = 0.0
        for term in query_tokens:
            freq = tf.get(term, 0)
            if not freq:
                continue
            denom = freq + self.k1 * (1 - self.b + self.b * dl / self.avgdl)
            total += self._idf(term) * freq * (self.k1 + 1) / denom
        return total


# --------------------------------------------------------------------------
# Search
# --------------------------------------------------------------------------
def hybrid_search(query, rows, limit=5):
    """BM25 ranking + exact/regex phrase boost."""
    q_tokens = tokenize(query)
    bm25 = BM25([weighted_text(r, r["_domain"]) for r in rows])
    q_lower = query.lower().strip()

    results = []
    for i, row in enumerate(rows):
        score = bm25.score(q_tokens, i)
        if score <= 0:
            continue
        # regex / phrase boost: full query or any 3+ char token found verbatim
        text = weighted_text(row, row["_domain"]).lower()
        if q_lower and q_lower in text:
            score += 5.0
        for tok in set(q_tokens):
            if len(tok) >= 3 and tok in text:
                score += 1.0
        results.append((score, row))

    results.sort(key=lambda pair: pair[0], reverse=True)
    return results[:limit]


def detect_domain(query, top_per_domain=3):
    """Auto-detect the best domain for a query by cross-domain BM25 strength.

    Exact font-name queries (e.g. "Vazirmatn") are routed directly to the
    fonts domain - users asking for a font by name expect the font record.
    """
    q = query.strip().lower()
    runner_up = None
    if q:
        fonts = load_domain("fonts")
        for f in fonts:
            if q in (f["name"].lower(), f["css_family"].lower()):
                # still compute runner-up for the JSON contract
                ranked = _bm25_domain_ranking(query)
                runner_up = ranked[1][0] if len(ranked) > 1 else None
                return "fonts", runner_up
    ranked = _bm25_domain_ranking(query, top_per_domain=top_per_domain)
    best, best_score = ranked[0]
    runner_up = ranked[1][0] if len(ranked) > 1 else None
    if best_score <= 0:
        return None, runner_up
    return best, runner_up


def _bm25_domain_ranking(query, top_per_domain=3):
    scores = {}
    for domain in DOMAIN_FILES:
        rows = load_domain(domain)
        hits = hybrid_search(query, rows, limit=top_per_domain)
        scores[domain] = sum(s for s, _ in hits)
    ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    return ranked


# --------------------------------------------------------------------------
# Output helpers
# --------------------------------------------------------------------------
def truncate(value, limit, full):
    value = str(value)
    return value if full or len(value) <= limit else value[: limit - 1] + "\u2026"


def display_order(row, domain):
    """Pick the fields (and order) to show for each domain."""
    orders = {
        "fonts": ["name", "category", "style", "license", "popularity",
                  "best_for", "weights", "variable_font", "farsi_digits",
                  "status", "google_fonts_url", "github_url"],
        "use-cases": ["use_case", "title", "project_type", "primary_font",
                      "alternatives", "latin_pairing", "weights_needed", "notes"],
        "integration": ["method", "best_for", "setup_time", "performance",
                        "snippet", "notes"],
        "performance": ["technique", "impact", "implementation", "priority",
                        "notes"],
        "licenses": ["license_type", "fonts", "commercial_use", "modification",
                     "attribution", "notes"],
    }
    return [(k, row.get(k, "")) for k in orders.get(domain, []) if row.get(k)]


def print_results(query, domain, runner_up, results, full, as_json):
    if as_json:
        payload = {
            "mode": "search",
            "query": query,
            "domain": domain,
            "runner_up_domain": runner_up,
            "count": len(results),
            "results": [
                {"score": round(score, 3),
                 "data": {k: v for k, v in row.items() if not k.startswith("_")}}
                for score, row in results
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    if not results:
        print(f'0 results for "{query}".')
        print("Do not fabricate output: retry with broader keywords, or fall back to "
              "the defaults (UI: Vazirmatn | reading: Amiri | headlines: Lalezar) and "
              "state that no database match was found.")
        return

    print(f'Domain: {domain}' + (f' (runner-up: {runner_up})' if runner_up else ''))
    print(f'{len(results)} result(s) for "{query}"\n')
    for n, (score, row) in enumerate(results, 1):
        print(f"{n}. {row.get('name') or row.get('title') or row.get('use_case') or row.get('method') or row.get('technique') or row.get('license_type')}  [score {score:.2f}]")
        for key, value in display_order(row, domain):
            if key in ("name", "title", "use_case", "method", "technique", "license_type"):
                continue
            print(f"   {key}: {truncate(value, 120, full)}")
        print()


# --------------------------------------------------------------------------
# Font recommendation mode
# --------------------------------------------------------------------------
USE_CASE_TOKENS = {
    "modern-web-ui": ["ui", "web", "interface", "app", "modern", "saas"],
    "dashboard": ["dashboard", "admin", "panel", "analytics", "charts"],
    "long-form-reading": ["reading", "book", "books", "long-form", "article", "ebook"],
    "headlines-posters": ["headline", "headlines", "poster", "display", "banner", "marketing"],
    "poetry-calligraphy": ["poetry", "calligraphy", "nastaliq", "literary", "poem"],
    "corporate-commercial": ["corporate", "commercial", "business", "enterprise", "company"],
    "bilingual-ui": ["bilingual", "multilingual", "latin", "mixed"],
    "ecommerce": ["ecommerce", "shop", "store", "cart", "product"],
    "blog-magazine": ["blog", "magazine", "editorial", "news"],
    "children-app": ["children", "kids", "child", "playful", "school"],
    "quranic-religious": ["quran", "quranic", "religious", "mosque", "islamic"],
    "mobile-app": ["mobile", "android", "ios", "phone"],
}


def font_recommendation(use_case, style=None, license_req=None, as_json=False):
    fonts = load_domain("fonts")
    uc_tokens = tokenize(use_case)
    uc_lower = use_case.lower()

    # 1. Find the closest use-case pattern (token overlap, then substring)
    patterns = load_domain("use-cases")
    best_pattern, best_overlap = None, 0
    for p in patterns:
        key_tokens = set(tokenize(p["use_case"])) | set(USE_CASE_TOKENS.get(p["use_case"], []))
        overlap = len(key_tokens & set(uc_tokens))
        if p["use_case"] in uc_lower or uc_lower in p["use_case"]:
            overlap += 3
        if overlap > best_overlap:
            best_pattern, best_overlap = p, overlap

    def passes_license(font):
        if not license_req or license_req == "any":
            return True
        lic = font["license"]
        if license_req in ("free", "open-source", "opensource", "oss"):
            return lic in ("SIL OFL 1.1", "SIL OFL", "Free Distribution")
        if license_req == "commercial":
            return "Commercial" in lic or lic in ("SIL OFL 1.1", "SIL OFL")
        return True

    def passes_style(font):
        if not style or style == "any":
            return True
        s = style.lower()
        return (s in font["category"].lower()
                or font["category"].lower() in s
                or s in font["style"].lower())

    by_name = {f["name"].lower(): f for f in fonts}

    def pick(candidates):
        """Return first candidates that pass license + style filters."""
        chosen = []
        for name in candidates:
            name = name.replace(" (commercial)", "").replace(" (legacy)", "").strip()
            font = by_name.get(name.lower())
            if font and passes_license(font) and passes_style(font):
                chosen.append(font)
        return chosen

    fallback_used = False
    chosen = []
    if best_pattern:
        chosen = pick([best_pattern["primary_font"]]
                      + [a for a in best_pattern["alternatives"].split(";")])
    if not chosen:
        # Fallback: score all fonts directly
        fallback_used = True
        scored = hybrid_search(
            " ".join(uc_tokens) + (f" {style}" if style else ""),
            fonts, limit=10)
        chosen = [row for _, row in scored
                  if passes_license(row) and passes_style(row)]
        if not chosen:
            chosen = [row for _, row in scored]

    primary = chosen[0] if chosen else None
    alternatives = chosen[1:4]

    if as_json:
        print(json.dumps({
            "mode": "font-recommendation",
            "use_case": use_case,
            "style": style or "any",
            "license": license_req or "any",
            "matched_pattern": best_pattern["use_case"] if best_pattern else None,
            "fallback_used": fallback_used,
            "primary": primary,
            "alternatives": alternatives,
            "count": len(chosen),
        }, ensure_ascii=False, indent=2))
        return

    if not primary:
        print(f"0 results: no font matched use-case '{use_case}'.")
        print("Defaults: UI: Vazirmatn | reading: Amiri | headlines: Lalezar")
        return

    print(f"Font recommendation  [use-case: {use_case}"
          + (f" | style: {style}" if style else "")
          + (f" | license: {license_req}" if license_req else "") + "]")
    if best_pattern:
        print(f"Matched pattern: {best_pattern['title']}\n")
    print(f"PRIMARY: {primary['name']}")
    print(f"   category: {primary['category']} | license: {primary['license']} "
          f"| variable: {primary['variable_font']} | popularity: {primary['popularity']}/5")
    print(f"   style: {truncate(primary['style'], 120, True)}")
    print(f"   best for: {primary['best_for']}")
    if alternatives:
        print("\nALTERNATIVES:")
        for alt in alternatives:
            print(f"   - {alt['name']} ({alt['category']}, {alt['license']})")
    if primary["google_fonts_url"]:
        print(f"\nNext: generate CSS ->  search.py \"\" --generate-css --font "
              f"\"{primary['name']}\" --method google-fonts")


# --------------------------------------------------------------------------
# CSS generation mode
# --------------------------------------------------------------------------
def generate_css(font_name, method, as_json=False):
    fonts = load_domain("fonts")
    font = next((f for f in fonts
                 if f["name"].lower() == font_name.lower()
                 or f["css_family"].lower() == font_name.lower()), None)
    if not font:
        msg = f"Font '{font_name}' not found in the database."
        if as_json:
            print(json.dumps({"mode": "generate-css", "error": msg}))
        else:
            print(f"0 results: {msg}")
        return
    if not method:
        method = "google-fonts"

    family = font["css_family"]
    encoded = font["name"].replace(" ", "+")
    pkg = font["jsdelivr_package"]
    weights = [400, 700]

    snippets = []
    if method == "google-fonts":
        if not font["google_fonts_url"]:
            snippets.append(f"/* {font['name']} is not available on Google Fonts - "
                            f"use jsdelivr or self-hosted instead */")
        else:
            snippets.append(
                "<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">\n"
                "<link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>\n"
                f"<link href=\"https://fonts.googleapis.com/css2?family={encoded}"
                ":wght@400;700&display=swap\" rel=\"stylesheet\">")
            snippets.append(f"body {{ font-family: '{family}', Tahoma, sans-serif; }}")
    elif method == "jsdelivr":
        for w in weights:
            wname = {400: "Regular", 700: "Bold"}.get(w, "Regular")
            snippets.append(
                f"@font-face {{\n  font-family: '{family}';\n"
                f"  src: url('https://cdn.jsdelivr.net/npm/{pkg}@latest/dist/"
                f"{font['name']}-{wname}.woff2') format('woff2');\n"
                f"  font-weight: {w};\n  font-display: swap;\n}}")
        snippets.append(f"body {{ font-family: '{family}', Tahoma, sans-serif; }}")
    elif method == "self-hosted":
        for w in weights:
            wname = {400: "Regular", 700: "Bold"}.get(w, "Regular")
            snippets.append(
                f"@font-face {{\n  font-family: '{family}';\n"
                f"  src: url('/fonts/{font['name']}-{wname}.woff2') format('woff2'),\n"
                f"       url('/fonts/{font['name']}-{wname}.woff') format('woff');\n"
                f"  font-weight: {w};\n  font-display: swap;\n}}")
        snippets.append(
            "<link rel=\"preload\" href=\"/fonts/"
            f"{font['name']}-Regular.woff2\" as=\"font\" type=\"font/woff2\" crossorigin>")
    elif method in ("fontsource", "fontsource-npm"):
        snippets.append(f"npm install @fontsource/{pkg}")
        snippets.append(f"import '@fontsource/{pkg}/400.css';\n"
                        f"import '@fontsource/{pkg}/700.css';")
        snippets.append(f"body {{ font-family: '{family}', Tahoma, sans-serif; }}")
    elif method == "variable":
        if font["variable_font"] != "true":
            snippets.append(f"/* {font['name']} does not offer a variable font - "
                            f"use google-fonts or self-hosted instead */")
        elif font["google_fonts_url"]:
            snippets.append(
                f"@import url('https://fonts.googleapis.com/css2?family={encoded}"
                ":wght@100..900&display=swap');")
            snippets.append(":root { font-variation-settings: 'wght' 400; }")
        else:
            snippets.append(
                f"@font-face {{\n  font-family: '{family}';\n"
                f"  src: url('/fonts/{font['name']}-Variable.woff2') "
                "format('woff2-variations');\n  font-weight: 100 900;\n"
                "  font-display: swap;\n}")
    else:
        msg = f"Unknown method '{method}'. Valid: google-fonts, jsdelivr, self-hosted, fontsource-npm, variable"
        if as_json:
            print(json.dumps({"mode": "generate-css", "error": msg}))
        else:
            print(msg)
        return

    if as_json:
        print(json.dumps({
            "mode": "generate-css",
            "font": font["name"],
            "method": method,
            "license": font["license"],
            "css": "\n\n".join(snippets),
        }, ensure_ascii=False, indent=2))
        return

    print(f"CSS for {font['name']} via {method}  [license: {font['license']}]\n")
    print("\n\n".join(snippets))
    print("\nChecklist: font-display: swap set | preconnect added | woff2 first | "
          "fallback stack declared | license verified for your usage.")


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def build_parser():
    p = argparse.ArgumentParser(
        prog="search.py",
        description="BM25 + regex hybrid search engine for the Persian Font Use Skill")
    p.add_argument("query", nargs="?", default="",
                   help="search query (empty when using a mode flag)")
    p.add_argument("--domain", choices=list(DOMAIN_FILES), default=None,
                   help="restrict search to one domain (auto-detects when omitted)")
    p.add_argument("-n", "--max-results", type=int, default=5)
    p.add_argument("--json", action="store_true", help="JSON output")
    p.add_argument("--full", action="store_true", help="no truncation")
    p.add_argument("--font-recommendation", action="store_true",
                   help="recommend fonts for a use case")
    p.add_argument("--use-case", dest="use_case", default=None)
    p.add_argument("--style", default=None)
    p.add_argument("--license", dest="license", default=None,
                   help="free | commercial | any")
    p.add_argument("--generate-css", dest="generate_css", action="store_true",
                   help="generate integration CSS")
    p.add_argument("--font", default=None)
    p.add_argument("--method", default="google-fonts",
                   help="google-fonts | jsdelivr | self-hosted | fontsource-npm | variable")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)

    if args.font_recommendation:
        if not args.use_case:
            print("error: --font-recommendation requires --use-case")
            return 2
        font_recommendation(args.use_case, args.style, args.license, args.json)
        return 0

    if args.generate_css:
        if not args.font:
            print("error: --generate-css requires --font")
            return 2
        generate_css(args.font, args.method, args.json)
        return 0

    query = (args.query or "").strip()
    if not query:
        build_parser().print_help()
        return 2

    domain, runner_up = detect_domain(query)
    if domain is None:
        domain = args.domain
    if domain is None:
        # nothing matched anywhere
        if args.json:
            print(json.dumps({"mode": "search", "query": query,
                              "domain": None, "runner_up_domain": None,
                              "count": 0, "results": []}, indent=2))
        else:
            print(f'0 results for "{query}" in any domain.')
            print("Do not fabricate output: retry with broader keywords, or fall "
                  "back to the defaults (UI: Vazirmatn | reading: Amiri | "
                  "headlines: Lalezar).")
        return 1

    rows = load_domain(domain)
    results = hybrid_search(query, rows, limit=max(1, args.max_results))
    print_results(query, domain, runner_up, results, args.full, args.json)
    return 0 if results else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        # downstream consumer closed the pipe (e.g. `search.py ... | head`)
        sys.exit(0)

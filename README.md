# Persian Font Use Skill 🇮🇷✨

**AI-powered Persian typography intelligence for web and mobile.** Searchable local database with 25 Persian fonts, 12 use cases, 6 integration methods, 10 performance optimizations, and 9 license types. Works as a skill/workflow for AI coding assistants (Claude Code, Windsurf, Cursor, etc.).

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.x](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/downloads/)
[![Fonts](https://img.shields.io/badge/fonts-25%20Persian-green.svg)](https://github.com/bazidasi/persian-font-ui-skill)

<div align="center">

**English** | [فارسی](README.fa.md)

</div>

## Preview

![Persian typography specimen](docs/typography-specimen.png)

## 🎯 Overview

The **Persian Font Use Skill** provides AI agents with intelligent Persian (Farsi) typography decision-making capabilities:

- **Searchable font database** - 25 fonts across 6 categories (sans-serif, serif, display, nastaliq)
- **Use case patterns** - 12 pre-defined patterns for dashboards, books, headlines, poetry, etc.
- **CSS integration snippets** - 6 methods (Google Fonts, jsDelivr, self-hosted, Fontsource NPM, variable)
- **Performance optimizations** - 10 techniques for fast font loading
- **License compliance** - 9 license types (OFL, commercial, legacy) with clear usage rights
- **BM25 search engine** - Intelligent query matching with auto-domain detection

## 📦 Installation

### Prerequisites

- Python 3.x (no external dependencies required)
- For CLI access: Add scripts directory to PATH

### Manual Setup

Clone this repository:
```bash
git clone https://github.com/bazidasi/persian-font-ui-skill.git
cd persian-font-ui-skill
```

### For Claude Code

The skill is located in `.claude/skills/persian-font-use-skill/` and ships with this repository. Claude will automatically use it when working on Persian typography tasks.

```bash
# Search the font database
python3 .claude/skills/persian-font-use-skill/scripts/search.py "Vazirmatn"

# Recommend a font for a use case
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --font-recommendation --use-case "dashboard" --style "modern"

# Generate integration CSS
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --generate-css --font "Vazirmatn" --method "google-fonts"
```

See [`CLAUDE.md`](CLAUDE.md) and [`SKILL.md`](.claude/skills/persian-font-use-skill/SKILL.md) for the full agent workflow.

### JavaScript Example

```javascript
const { PersianFontSkill } = require('./src/persian-font-skill');

const fontSkill = new PersianFontSkill();

// Get an intelligent recommendation
const recommendation = fontSkill.recommend({ useCase: 'web-ui', license: 'open-source' });
// Output: { primary: { name: 'Vazirmatn', ... }, alternatives: [...], reasoning: '...' }

// Get CSS integration code
const cssSnippet = fontSkill.generateCSS('Vazirmatn', {
  method: 'google-fonts',
  weights: [400, 700]
});
```

### Python Example

```python
from persian_font_skill import PersianFontSkill

font_skill = PersianFontSkill()

recommendation = font_skill.recommend(
    use_case='body-reading',
    license_type='free',
    style='serif'
)

print(recommendation)
# Both calling styles work:
# font_skill.recommend({'useCase': 'body-reading', 'license': 'open-source'})
```

## 🧠 Core Features

### 1. **Smart Font Recommendation Engine**

Analyzes project requirements and returns optimal font choices:

```javascript
const config = {
  useCase: 'headlines',        // web-ui | body-reading | headlines | calligraphy | legacy
  license: 'commercial',       // open-source | commercial | any
  style: 'sans-serif',         // sans-serif | serif | display | nastaliq
  weights: ['medium', 'bold'],
  variableFont: false,
  farsiDigits: true,
  bilingual: true
};

const result = fontSkill.recommend(config);
```

### 2. **Font Database**

Access detailed information about 25+ Persian fonts:

```javascript
const fontInfo = fontSkill.getFontDetails('Vazirmatn');
/*
Returns:
{
  name: 'Vazirmatn',
  cssFamily: 'Vazirmatn',
  category: 'Sans-Serif',
  style: 'Modern geometric, low contrast',
  popularity: 5,
  bestFor: ['UI', 'body text', 'web apps'],
  weights: ['Thin(100)', 'ExtraLight(200)', ..., 'Black(900)', 'Variable'],
  license: 'SIL OFL',
  sources: {
    googleFonts: 'https://fonts.google.com/specimen/Vazirmatn',
    github: 'https://github.com/rastikerdar/vazirmatn'
  }
}
*/
```

### 3. **CSS Code Generation**

Automatically generates production-ready CSS:

```javascript
// Google Fonts CDN
fontSkill.generateCSS('Vazirmatn', { method: 'google-fonts' });

// jsDelivr CDN
fontSkill.generateCSS('Sahel', { method: 'jsdelivr' });

// Custom @font-face
fontSkill.generateCSS('IRANSans', { 
  method: 'self-hosted',
  path: '/fonts/iransans/'
});
```

### 4. **License Checker**

Verify font licensing for your project:

```javascript
const licenseInfo = fontSkill.checkLicense('IRANSans', {
  commercialUse: true,
  modification: false,
  distribution: true
});

// Returns: { allowed: false, reason: 'Requires commercial license from Fontiran' }
```

### 5. **Performance Advisor**

Get optimization recommendations:

```javascript
const perfAdvice = fontSkill.getPerformanceTips('Vazirmatn', {
  target: 'web',
  audience: 'iran',
  connection: 'slow'
});
```

## 📊 Font Categories

### Sans-Serif (Modern UI)
- **Vazirmatn** - De-facto standard, 9 weights + variable
- **Sahel** - Friendly, Farsi-digit variants available
- **Estedad** - Rising star, screen-optimized
- **IRANSans** - Commercial benchmark in Iran
- **Parastoo** - Refined modern Persian

### Naskh / Serif (Reading)
- **Amiri** - Classical Naskh, perfect for books
- **Noto Naskh Arabic** - Android default, highly readable
- **Markazi Text** - Compact, clear for magazines
- **Tahrir** - Newspaper-optimized gray texture

### Display / Headlines
- **Lalezar** - Vintage Persian poster style
- **Noto Kufi Arabic** - Geometric, modern
- **Baloo Bhaijaan 2** - Playful, rounded

### Calligraphy (Nasta'liq)
- **IranNastaliq** - Traditional cascading script
- **Gulzar** - Contemporary Nasta'liq with Latin support

### Legacy Classics
- **Nazanin**, **Lotus**, **Titr**, **Yekan** - Institutional standards

## 🎨 Use Case Matrix

| Use Case | Primary Font | Alternatives | License |
|----------|-------------|--------------|---------|
| Modern Web UI | Vazirmatn | Sahel, Estedad | OFL |
| Dashboard | Vazirmatn | IRANSans, Sahel-FD | OFL/Commercial |
| Long-form Reading | Amiri | Noto Naskh, Markazi | OFL |
| Headlines/Posters | Lalezar | Noto Kufi, Titr | OFL/Legacy |
| Poetry/Calligraphy | IranNastaliq | Gulzar | Free |
| Corporate (Iran) | IRANSans | Vazirmatn | Commercial/OFL |
| Bilingual UI | Vazirmatn | Estedad, Noto Sans | OFL |

## 🔧 API Reference

### `PersianFontSkill` Class

#### Methods

##### `recommend(options: RecommendationOptions): FontRecommendation`

Get intelligent font recommendations.

**Parameters:**
- `useCase`: `'web-ui' | 'body-reading' | 'headlines' | 'calligraphy' | 'legacy' | 'bilingual'`
- `license`: `'open-source' | 'commercial' | 'any'`
- `style`: `'sans-serif' | 'serif' | 'display' | 'nastaliq' | 'any'`
- `weights`: `string[]` - Required font weights
- `variableFont`: `boolean` - Prefer variable fonts
- `farsiDigits`: `boolean` - Need Persian numerals
- `bilingual`: `boolean` - Latin script support needed

**Returns:** `FontRecommendation` object with primary, alternatives, and reasoning.

---

##### `getFontDetails(fontName: string): FontDetails`

Retrieve comprehensive font information.

**Parameters:**
- `fontName`: Name of the font (e.g., `'Vazirmatn'`, `'Amiri'`)

**Returns:** Complete font metadata including weights, sources, license.

---

##### `generateCSS(fontName: string, options?: CSSOptions): string`

Generate CSS integration code.

**Parameters:**
- `fontName`: Target font name
- `options.method`: `'google-fonts' | 'jsdelivr' | 'self-hosted' | 'fontsource'`
- `options.weights`: Number[] - Font weights to include
- `options.display`: `'swap' | 'block' | 'fallback' | 'optional'`
- `options.path`: string - For self-hosted (local path)

**Returns:** CSS string ready for insertion.

---

##### `checkLicense(fontName: string, usage: LicenseUsage): LicenseResult`

Verify licensing compliance.

**Parameters:**
- `fontName`: Font to check
- `usage.commercialUse`: boolean
- `usage.modification`: boolean
- `usage.distribution`: boolean
- `usage.attribution`: boolean

**Returns:** License compliance result with allowed actions and restrictions.

---

##### `getAllFonts(): FontDetails[]`

Retrieve complete font database.

**Returns:** Array of all 25+ font entries.

---

##### `getFontsByCategory(category: string): FontDetails[]`

Filter fonts by category.

**Categories:** `'sans-serif'`, `'serif'`, `'display'`, `'nastaliq'`, `'legacy'`

---

##### `compareFonts(fontNames: string[]): ComparisonResult`

Side-by-side comparison of multiple fonts.

---

##### `getPerformanceTips(fontName: string, context: PerformanceContext): PerformanceAdvice`

Optimization recommendations for web deployment.

## 📝 Examples

### Complete Web Project Setup

```javascript
import { PersianFontSkill } from 'persian-font-use-skill';

const fontSkill = new PersianFontSkill();

// Analyze project requirements
const projectConfig = {
  type: 'ecommerce',
  audience: 'iran',
  needs: ['ui', 'product-descriptions', 'headlines'],
  budget: 'zero', // open-source only
  performance: 'critical'
};

// Get comprehensive recommendation
const fonts = {
  ui: fontSkill.recommend({ 
    useCase: 'web-ui', 
    license: 'open-source',
    variableFont: true 
  }),
  body: fontSkill.recommend({ 
    useCase: 'body-reading', 
    license: 'open-source' 
  }),
  headlines: fontSkill.recommend({ 
    useCase: 'headlines', 
    license: 'open-source' 
  })
};

// Generate complete CSS
const css = `
/* UI Font */
${fontSkill.generateCSS(fonts.ui.primary.name, { method: 'google-fonts' })}

/* Body Font */
${fontSkill.generateCSS(fonts.body.primary.name, { method: 'google-fonts' })}

/* Headline Font */
${fontSkill.generateCSS(fonts.headlines.primary.name, { method: 'google-fonts' })}

:root {
  --font-ui: ${fonts.ui.primary.cssFamily};
  --font-body: ${fonts.body.primary.cssFamily};
  --font-display: ${fonts.headlines.primary.cssFamily};
}

body {
  font-family: var(--font-ui), sans-serif;
}

article {
  font-family: var(--font-body), serif;
}

h1, h2, h3 {
  font-family: var(--font-display), display;
}
`;

console.log(css);
```

### License Compliance Check

```javascript
const scenarios = [
  { font: 'Vazirmatn', use: 'commercial-app' },
  { font: 'IRANSans', use: 'commercial-app' },
  { font: 'Amiri', use: 'book-publishing' }
];

scenarios.forEach(({ font, use }) => {
  const result = fontSkill.checkLicense(font, {
    commercialUse: true,
    modification: false,
    distribution: true
  });
  
  console.log(`${font} for ${use}:`, 
    result.allowed ? '✅ Allowed' : '❌ Restricted',
    result.reason
  );
});
```

### Bilingual Font Pairing

```javascript
const pairings = fontSkill.getBilingualPairings({
  persianStyle: 'modern',
  latinStyle: 'geometric',
  useCase: 'tech-startup'
});

/*
Returns suggested pairings like:
- Vazirmatn (Persian) + Roboto (Latin)
- Estedad (Persian) + Inter (Latin)
- Sahel (Persian) + Open Sans (Latin)
*/
```

## 🌐 CDN Integration

### Google Fonts (Recommended for most fonts)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@100..900&display=swap" rel="stylesheet">
```

### jsDelivr (For GitHub-hosted fonts)

```html
<link href="https://cdn.jsdelivr.net/npm/sahel-font@latest/dist/Sahel.woff2" rel="preload" as="font" type="font/woff2" crossorigin>
```

### Fontsource (NPM-based)

```bash
npm install @fontsource/vazirmatn
```

```javascript
import '@fontsource/vazirmatn/400.css';
import '@fontsource/vazirmatn/700.css';
```

## 🎯 Decision Tree

```
Start
  │
  ├─ Need calligraphy/poetry? → IranNastaliq or Gulzar
  │
  ├─ Need headlines/display?
  │   ├─ Vintage poster style → Lalezar
  │   ├─ Modern geometric → Noto Kufi Arabic
  │   └─ Bold traditional → Titr (legacy)
  │
  ├─ Need body text/reading?
  │   ├─ Classical/literary → Amiri
  │   ├─ Modern books → Markazi Text
  │   └─ Screen reading → Noto Naskh Arabic
  │
  └─ Need UI/general purpose?
      ├─ Commercial project in Iran → IRANSans (paid)
      ├─ Open-source preferred → Vazirmatn (default)
      ├─ Need Farsi digits → Sahel-FD
      ├─ Bilingual focus → Estedad
      └─ Friendly/casual → Sahel
```

## 📋 Font Licensing Summary

| License Type | Fonts | Commercial Use | Modification | Attribution |
|-------------|-------|----------------|--------------|-------------|
| **SIL OFL** | Vazirmatn, Sahel, Amiri, Lalezar, Parastoo, Noto family | ✅ Yes | ✅ Yes | Recommended |
| **Commercial** | IRANSans, IRANSansX | ⚠️ Paid license | ❌ No | Required |
| **Free Personal** | B Nazanin, B Lotus, B Titr, B Yekan | ⚠️ Verify | ❌ No | Required |
| **Free Distribution** | IranNastaliq | ✅ Yes | ❌ No | Required |

## 🛠 Development

### Building from Source

```bash
# Clone repository
git clone https://github.com/bazidasi/persian-font-ui-skill.git
cd persian-font-ui-skill

# Install dependencies
npm install

# Run tests
npm test

# Build package
npm run build
```

### Running Tests

```bash
npm test
# or
pytest tests/
```

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Areas for Contribution

- Add more fonts to the database
- Improve recommendation algorithms
- Add support for more AI agent frameworks
- ~~Translate documentation into Persian~~ ✅ Done — see [`README.fa.md`](README.fa.md)
- Add visual font preview components
- Performance benchmarking tools

## 📄 License

This skill package is released under the **MIT License**. 

Note: Individual fonts have their own licenses (mostly SIL OFL). Always verify font-specific licensing before commercial use.

## 🙏 Acknowledgments

- **Saber Rastikerdar** - Creator of Vazirmatn, Sahel, and many foundational Persian open-source fonts
- **Google Fonts Team** - For hosting and maintaining numerous Persian typefaces
- **Fontiran** - For professional Persian typography (IRANSans family)
- **Borna Rayaneh** - Legacy Persian font classics
- **Khaled Hosny** - Creator of Amiri font

## 📚 Resources

- [Vazirmatn GitHub](https://github.com/rastikerdar/vazirmatn)
- [Google Fonts - Arabic/Persian](https://fonts.google.com/?subset=arabic)
- [Fontsource Persian Fonts](https://fontsource.org/fonts?category=arabic)
- [Rastikerdar Font Collection](https://github.com/rastikerdar)
- [Fontiran (Commercial)](https://fontiran.com)

## 📬 Contact & Support

- **GitHub Issues**: [Report bugs or request features](https://github.com/bazidasi/persian-font-ui-skill/issues)
- **Discussions**: [Community Q&A](https://github.com/bazidasi/persian-font-ui-skill/discussions)

---

**Made with ❤️ for the Persian-speaking community and beyond**

*Version 1.1.0*
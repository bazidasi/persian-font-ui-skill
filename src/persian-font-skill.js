/**
 * Persian Font Use Skill - JavaScript/TypeScript Implementation
 * 
 * A comprehensive AI agent skill for intelligent Persian (Farsi) font selection,
 * integration, and optimization.
 */

// Font database based on the comprehensive research report
const FONT_DATABASE = [
  {
    name: 'Vazirmatn',
    cssFamily: 'Vazirmatn',
    category: 'sans-serif',
    style: 'Modern geometric, low contrast',
    popularity: 5,
    bestFor: ['UI', 'body text', 'web apps', 'dashboards'],
    weights: ['Thin(100)', 'ExtraLight(200)', 'Light(300)', 'Regular(400)', 'Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Black(900)', 'Variable'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/specimen/Vazirmatn',
      github: 'https://github.com/rastikerdar/vazirmatn',
      fontsource: 'https://fontsource.org/fonts/vazirmatn'
    },
    variableFont: true,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Vazir',
    cssFamily: 'Vazir',
    category: 'sans-serif',
    style: 'Modern, based on DejaVu Sans',
    popularity: 3,
    bestFor: ['Legacy projects'],
    weights: ['Thin', 'Light', 'Regular', 'Medium', 'Bold', 'Black'],
    license: 'SIL OFL',
    sources: {
      github: 'https://github.com/rastikerdar/vazir-font'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'archived'
  },
  {
    name: 'Sahel',
    cssFamily: 'Sahel',
    category: 'sans-serif',
    style: 'Open, friendly, based on DejaVu Sans',
    popularity: 4,
    bestFor: ['UI', 'headings', 'Farsi-digit interfaces'],
    weights: ['Regular', 'Bold', 'Black', 'Variable'],
    license: 'SIL OFL',
    sources: {
      github: 'https://github.com/rastikerdar/sahel-font',
      jsdelivr: 'https://www.jsdelivr.com/package/npm/sahel-font'
    },
    variableFont: true,
    farsiDigits: true,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Samim',
    cssFamily: 'Samim',
    category: 'sans-serif',
    style: 'Modern, rounded humanist',
    popularity: 2,
    bestFor: ['Legacy UI'],
    weights: ['Regular', 'Bold'],
    license: 'SIL OFL',
    sources: {
      github: 'https://github.com/rastikerdar/samim-font'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'discontinued'
  },
  {
    name: 'Estedad',
    cssFamily: 'Estedad',
    category: 'sans-serif',
    style: 'Arabic–Latin sans, low contrast, screen-optimized',
    popularity: 4,
    bestFor: ['Web body text', 'bilingual UI'],
    weights: ['Thin(100)', 'ExtraLight(200)', 'Light(300)', 'Regular(400)', 'Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Black(900)', 'Variable'],
    license: 'SIL OFL',
    sources: {
      github: 'https://github.com/aminabedi68/Estedad'
    },
    variableFont: true,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Shabnam',
    cssFamily: 'Shabnam',
    category: 'sans-serif',
    style: 'Clean humanist',
    popularity: 2,
    bestFor: ['Legacy UI', 'body'],
    weights: ['Regular', 'Bold'],
    license: 'SIL OFL',
    sources: {
      github: 'https://github.com/rastikerdar/shabnam-font',
      unpkg: 'https://app.unpkg.com/shabnam-font@5.0.0/files/dist'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'discontinued'
  },
  {
    name: 'Tanha',
    cssFamily: 'Tanha',
    category: 'sans-serif',
    style: 'Single-weight display sans, based on Samim/Vazir',
    popularity: 2,
    bestFor: ['Headlines', 'short UI'],
    weights: ['Regular'],
    license: 'SIL OFL',
    sources: {
      github: 'https://github.com/rastikerdar/tanha-font'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'discontinued'
  },
  {
    name: 'Gandom',
    cssFamily: 'Gandom',
    category: 'serif',
    style: 'Based on Noto Serif',
    popularity: 2,
    bestFor: ['Reading', 'books'],
    weights: ['Regular', 'Bold'],
    license: 'SIL OFL',
    sources: {
      github: 'https://github.com/rastikerdar/gandom-font',
      jsdelivr: 'https://www.jsdelivr.com/package/npm/gandom-font'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'discontinued'
  },
  {
    name: 'Parastoo',
    cssFamily: 'Parastoo',
    category: 'sans-serif',
    style: 'Refined modern Persian',
    popularity: 4,
    bestFor: ['Print & digital body', 'books'],
    weights: ['Regular', 'Bold'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/specimen/Parastoo',
      github: 'https://github.com/rastikerdar/parastoo-font'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Lalezar',
    cssFamily: 'Lalezar',
    category: 'display',
    style: 'Bold decorative, vintage Persian poster style',
    popularity: 4,
    bestFor: ['Headlines', 'posters', 'branding'],
    weights: ['Regular'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/specimen/Lalezar',
      adobeFonts: 'https://fonts.adobe.com/fonts/lalezar'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Noto Naskh Arabic',
    cssFamily: 'Noto Naskh Arabic',
    category: 'serif',
    style: 'Traditional Naskh, screen-optimized',
    popularity: 4,
    bestFor: ['Body text', 'long reading', 'apps'],
    weights: ['Regular', 'Medium', 'SemiBold', 'Bold'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Noto Sans Arabic',
    cssFamily: 'Noto Sans Arabic',
    category: 'sans-serif',
    style: 'Unmodulated, neutral UI sans',
    popularity: 4,
    bestFor: ['UI', 'multilingual interfaces'],
    weights: ['Thin', 'ExtraLight', 'Light', 'Regular', 'Medium', 'SemiBold', 'Bold', 'ExtraBold', 'Black'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/noto/specimen/Noto+Sans+Arabic'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Noto Kufi Arabic',
    cssFamily: 'Noto Kufi Arabic',
    category: 'display',
    style: 'Geometric Kufi, modern',
    popularity: 3,
    bestFor: ['Headings', 'signage', 'titles'],
    weights: ['Thin(100)', 'ExtraLight(200)', 'Light(300)', 'Regular(400)', 'Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Black(900)', 'Variable'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/noto/specimen/Noto+Kufi+Arabic',
      fontsource: 'https://fontsource.org/fonts/noto-kufi-arabic'
    },
    variableFont: true,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Amiri',
    cssFamily: 'Amiri',
    category: 'serif',
    style: 'Classical Naskh revival, calligraphic',
    popularity: 4,
    bestFor: ['Books', 'Quranic text', 'literary typesetting'],
    weights: ['Regular', 'Bold', 'Italic', 'Bold Italic'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/specimen/Amiri',
      amiriQuran: 'https://fonts.google.com/specimen/Amiri+Quran'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Markazi Text',
    cssFamily: 'Markazi Text',
    category: 'serif',
    style: 'Open, clear Naskh with compact stance',
    popularity: 3,
    bestFor: ['Body text', 'books', 'magazines'],
    weights: ['Regular', 'Medium', 'SemiBold', 'Bold'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/specimen/Markazi+Text',
      fontSquirrel: 'https://www.fontsquirrel.com/fonts/markazi-text'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Gulzar',
    cssFamily: 'Gulzar',
    category: 'nastaliq',
    style: 'Contemporary typographic Nasta\'liq + Latin',
    popularity: 3,
    bestFor: ['Urdu/Persian Nasta\'liq reading', 'literature'],
    weights: ['Regular'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/specimen/Gulzar',
      github: 'https://github.com/googlefonts/Gulzar'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Baloo Bhaijaan 2',
    cssFamily: 'Baloo Bhaijaan 2',
    category: 'display',
    style: 'Rounded, playful, friendly',
    popularity: 3,
    bestFor: ['Children\'s content', 'casual UI', 'marketing'],
    weights: ['Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Variable'],
    license: 'SIL OFL',
    sources: {
      googleFonts: 'https://fonts.google.com/specimen/Baloo+Bhaijaan+2'
    },
    variableFont: true,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'IRANSans',
    cssFamily: 'IRANSans',
    category: 'sans-serif',
    style: 'Modern Persian humanist sans',
    popularity: 5,
    bestFor: ['Corporate UI', 'web', 'body'],
    weights: ['Light', 'Regular', 'Medium', 'Bold', 'Black'],
    license: 'Commercial',
    sources: {
      fontiran: 'https://fontiran.com',
      wrapper: 'https://github.com/akiarostami/iransans'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'commercial'
  },
  {
    name: 'IranNastaliq',
    cssFamily: 'IranNastaliq',
    category: 'nastaliq',
    style: 'Cascading calligraphic Nasta\'liq',
    popularity: 3,
    bestFor: ['Poetry', 'decorative headlines', 'literary'],
    weights: ['Regular'],
    license: 'Free Distribution',
    sources: {
      github: 'https://github.com/farsi-fonts/fonts-irannastaliq',
      kdeStore: 'https://store.kde.org/p/2304537'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: false,
    status: 'active'
  },
  {
    name: 'Tahrir',
    cssFamily: 'Tahrir',
    category: 'serif',
    style: 'Iranian-Arabic Naskh hybrid, optimized gray texture',
    popularity: 3,
    bestFor: ['Newspapers', 'body text', 'print'],
    weights: ['Light', 'Regular', 'Medium', 'SemiBold', 'Bold', 'Black'],
    license: 'Proprietary',
    sources: {
      noonFont: 'https://noonfont.com/fonts/tahrir'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  },
  {
    name: 'Nazanin',
    cssFamily: 'Nazanin',
    category: 'serif',
    style: 'Traditional Persian display lettering',
    popularity: 3,
    bestFor: ['Documents', 'books', 'newspapers'],
    weights: ['Light', 'Bold'],
    license: 'Free Personal',
    sources: {
      myFonts: 'https://www.myfonts.com/collections/nazanin-lt-font-linotype',
      github: 'https://github.com/rahatool/persian-fonts'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'legacy'
  },
  {
    name: 'Lotus',
    cssFamily: 'Lotus',
    category: 'display',
    style: 'Compact calligraphic, ornamental',
    popularity: 2,
    bestFor: ['Titles', 'decorative'],
    weights: ['Regular', 'Bold'],
    license: 'Free Personal',
    sources: {
      arabicFonts: 'https://arabicfonts.net/fonts/b-lotus-regular',
      github: 'https://github.com/rahatool/persian-fonts'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'legacy'
  },
  {
    name: 'Titr',
    cssFamily: 'Titr',
    category: 'display',
    style: 'Heavy bold headline',
    popularity: 3,
    bestFor: ['Headlines', 'titles', 'posters'],
    weights: ['Bold'],
    license: 'Free Personal',
    sources: {
      fontLibrary: 'https://fontlibrary.org/en/font/titr',
      github: 'https://github.com/rahatool/persian-fonts'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'legacy'
  },
  {
    name: 'Yekan',
    cssFamily: 'Yekan',
    category: 'sans-serif',
    style: 'Calm modern sans, rounded movement',
    popularity: 3,
    bestFor: ['UI labels', 'packaging', 'wayfinding'],
    weights: ['Regular', 'Bold'],
    license: 'Free Personal',
    sources: {
      cdnFonts: 'https://www.cdnfonts.com/iranian-sans.font',
      fontsAddict: 'https://www.fontsaddict.com/font/b-yekan.html'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'legacy'
  },
  {
    name: 'Iranian Sans',
    cssFamily: 'Iranian Sans',
    category: 'sans-serif',
    style: 'Open-source Persian sans',
    popularity: 2,
    bestFor: ['Open-source web/desktop'],
    weights: ['Regular(400)', 'ExtraBold(800)'],
    license: 'SIL OFL',
    sources: {
      fontLibrary: 'https://fontlibrary.org/en/font/iranian-sans',
      github: 'https://github.com/font-store/font-Iranian'
    },
    variableFont: false,
    farsiDigits: false,
    bilingual: true,
    status: 'active'
  }
];

/**
 * PersianFontSkill Class
 * Main class for Persian font recommendation and integration
 */
class PersianFontSkill {
  constructor() {
    this.fonts = FONT_DATABASE;
  }

  /**
   * Get intelligent font recommendations based on project requirements
   * @param {Object} options - Recommendation options
   * @returns {Object} Font recommendation result
   */
  recommend(options = {}) {
    const {
      useCase = 'web-ui',
      license = 'any',
      style = 'any',
      weights = [],
      variableFont = false,
      farsiDigits = false,
      bilingual = true
    } = options;

    // Filter fonts based on criteria
    let candidates = this.fonts.filter(font => {
      // License filter
      if (license !== 'any') {
        if (license === 'open-source' && font.license !== 'SIL OFL') return false;
        if (license === 'commercial' && font.license === 'SIL OFL') return false;
      }

      // Style filter
      if (style !== 'any' && font.category !== style) return false;

      // Farsi digits filter
      if (farsiDigits && !font.farsiDigits) return false;

      // Status filter (exclude discontinued/archived unless legacy)
      if (useCase !== 'legacy' && ['discontinued', 'archived'].includes(font.status)) return false;

      return true;
    });

    // Score and sort by use case match
    candidates = candidates.map(font => ({
      ...font,
      score: this._calculateScore(font, useCase, variableFont, bilingual)
    })).sort((a, b) => b.score - a.score);

    // Return top recommendations
    const primary = candidates[0] || null;
    const alternatives = candidates.slice(1, 4);

    return {
      primary,
      alternatives: alternatives.map(a => ({
        name: a.name,
        cssFamily: a.cssFamily,
        category: a.category,
        license: a.license
      })),
      reasoning: this._generateReasoning(primary, useCase),
      totalMatches: candidates.length
    };
  }

  /**
   * Calculate relevance score for a font
   * @private
   */
  _calculateScore(font, useCase, variableFont, bilingual) {
    let score = font.popularity * 20; // Base score from popularity

    // Use case matching
    const useCaseMap = {
      'web-ui': ['UI', 'web apps', 'dashboards'],
      'body-reading': ['body text', 'books', 'reading'],
      'headlines': ['Headlines', 'posters', 'titles'],
      'calligraphy': ['Poetry', 'literary', 'Nasta\'liq'],
      'legacy': ['Documents', 'newspapers'],
      'bilingual': ['bilingual', 'multilingual']
    };

    const targetUses = useCaseMap[useCase] || [];
    targetUses.forEach(target => {
      if (font.bestFor.some(best => best.toLowerCase().includes(target.toLowerCase()))) {
        score += 30;
      }
    });

    // Variable font bonus
    if (variableFont && font.variableFont) {
      score += 25;
    }

    // Bilingual bonus
    if (bilingual && font.bilingual) {
      score += 10;
    }

    // Active status bonus
    if (font.status === 'active') {
      score += 15;
    }

    return score;
  }

  /**
   * Generate reasoning for recommendation
   * @private
   */
  _generateReasoning(font, useCase) {
    if (!font) return 'No suitable font found for the given criteria.';
    
    return `Recommended ${font.name} for ${useCase} because it's optimized for ${font.bestFor.slice(0, 2).join(', ')}. ` +
           `License: ${font.license}. Available in ${font.weights.length} weights.`;
  }

  /**
   * Retrieve comprehensive font information
   * @param {string} fontName - Name of the font
   * @returns {Object|null} Font details or null if not found
   */
  getFontDetails(fontName) {
    const font = this.fonts.find(f => 
      f.name.toLowerCase() === fontName.toLowerCase() ||
      f.cssFamily.toLowerCase() === fontName.toLowerCase()
    );
    return font || null;
  }

  /**
   * Generate CSS integration code
   * @param {string} fontName - Target font name
   * @param {Object} options - CSS generation options
   * @returns {string} CSS code
   */
  generateCSS(fontName, options = {}) {
    const font = this.getFontDetails(fontName);
    if (!font) return `/* Font '${fontName}' not found */`;

    const {
      method = 'google-fonts',
      weights = [400, 700],
      display = 'swap',
      path = '/fonts/'
    } = options;

    switch (method) {
      case 'google-fonts':
        return this._generateGoogleFontsCSS(font, weights, display);
      
      case 'jsdelivr':
        return this._generateJsDelivrCSS(font, weights, display);
      
      case 'self-hosted':
        return this._generateSelfHostedCSS(font, weights, display, path);
      
      case 'fontsource':
      case 'fontsource-npm':
        return this._generateFontsourceCSS(font, weights);
      
      case 'variable':
        return this._generateVariableCSS(font, display);
      
      default:
        return `/* Unknown method: ${method} */`;
    }
  }

  /**
   * Generate Google Fonts CSS
   * @private
   */
  _generateGoogleFontsCSS(font, weights, display) {
    if (!font.sources.googleFonts) {
      return `/* ${font.name} is not available on Google Fonts */`;
    }

    const weightParam = weights.join(',');
    return `@import url('https://fonts.googleapis.com/css2?family=${encodeURIComponent(font.name)}:wght@${weightParam}&display=${display}');`;
  }

  /**
   * Generate jsDelivr CDN CSS
   * @private
   */
  _generateJsDelivrCSS(font, weights, display) {
    const packageName = font.name.toLowerCase().replace(/\s+/g, '-');
    let css = `/* ${font.name} via jsDelivr CDN */\n`;
    
    weights.forEach(weight => {
      const fileName = `${font.name}-${this._weightToFileName(weight)}.woff2`;
      css += `@font-face {
  font-family: '${font.cssFamily}';
  src: url('https://cdn.jsdelivr.net/npm/${packageName}@latest/dist/${fileName}') format('woff2');
  font-weight: ${weight};
  font-display: ${display};
}\n\n`;
    });
    
    return css;
  }

  /**
   * Generate self-hosted @font-face CSS
   * @private
   */
  _generateSelfHostedCSS(font, weights, display, path) {
    let css = `/* ${font.name} - Self-hosted */\n`;
    
    weights.forEach(weight => {
      const fileName = `${font.name}-${this._weightToFileName(weight)}`;
      css += `@font-face {
  font-family: '${font.cssFamily}';
  src: url('${path}${fileName}.woff2') format('woff2'),
       url('${path}${fileName}.woff') format('woff');
  font-weight: ${weight};
  font-display: ${display};
}\n\n`;
    });
    
    return css;
  }

  /**
   * Generate Fontsource import CSS
   * @private
   */
  _generateFontsourceCSS(font, weights) {
    if (!font.sources.fontsource) {
      return `/* ${font.name} is not available on Fontsource */`;
    }

    let css = `/* ${font.name} via Fontsource */\n`;
    weights.forEach(weight => {
      css += `import '@fontsource/${font.name.toLowerCase().replace(/\s+/g, '-')}/${weight}.css';\n`;
    });
    return css;
  }

  /**
   * Generate variable font CSS (single file, all weights)
   * @private
   */
  _generateVariableCSS(font, display) {
    if (!font.variableFont) {
      return `/* ${font.name} does not offer a variable font - use a static method instead */`;
    }

    if (font.sources.googleFonts) {
      const encodedName = encodeURIComponent(font.name);
      return `/* ${font.name} - Variable font via Google Fonts (single file, all weights) */\n` +
             `@import url('https://fonts.googleapis.com/css2?family=${encodedName}:wght@100..900&display=${display}');\n\n` +
             `:root {\n  font-variation-settings: 'wght' 400; /* 100-900 supported */\n}`;
    }

    return `/* ${font.name} - Self-hosted variable font */\n` +
           `@font-face {\n` +
           `  font-family: '${font.cssFamily}';\n` +
           `  src: url('/fonts/${font.name}-Variable.woff2') format('woff2-variations');\n` +
           `  font-weight: 100 900;\n` +
           `  font-display: ${display};\n}`;
  }

  /**
   * Convert weight number to filename format
   * @private
   */
  _weightToFileName(weight) {
    const weightMap = {
      100: 'thin',
      200: 'extralight',
      300: 'light',
      400: 'regular',
      500: 'medium',
      600: 'semibold',
      700: 'bold',
      800: 'extrabold',
      900: 'black'
    };
    return weightMap[weight] || 'regular';
  }

  /**
   * Verify licensing compliance
   * @param {string} fontName - Font to check
   * @param {Object} usage - Usage requirements
   * @returns {Object} License compliance result
   */
  checkLicense(fontName, usage = {}) {
    const font = this.getFontDetails(fontName);
    if (!font) {
      return {
        allowed: false,
        reason: `Font '${fontName}' not found`
      };
    }

    const {
      commercialUse = false,
      modification = false,
      distribution = false,
      attribution = true
    } = usage;

    const licenseRules = {
      'SIL OFL': {
        commercialUse: true,
        modification: true,
        distribution: true,
        attribution: 'recommended'
      },
      'Commercial': {
        commercialUse: 'paid',
        modification: false,
        distribution: false,
        attribution: 'required'
      },
      'Free Personal': {
        commercialUse: 'verify',
        modification: false,
        distribution: false,
        attribution: 'required'
      },
      'Free Distribution': {
        commercialUse: true,
        modification: false,
        distribution: true,
        attribution: 'required'
      },
      'Proprietary': {
        commercialUse: 'verify',
        modification: false,
        distribution: false,
        attribution: 'required'
      }
    };

    const rules = licenseRules[font.license];
    if (!rules) {
      return {
        allowed: false,
        reason: 'Unknown license type'
      };
    }

    // Check commercial use
    if (commercialUse) {
      if (rules.commercialUse === 'paid') {
        return {
          allowed: false,
          reason: `Requires commercial license from ${font.sources.fontiran || 'vendor'}`,
          action: 'Purchase license'
        };
      }
      if (rules.commercialUse === 'verify') {
        return {
          allowed: false,
          reason: 'Commercial use requires verification - check specific license terms',
          action: 'Review license agreement'
        };
      }
      if (!rules.commercialUse) {
        return {
          allowed: false,
          reason: 'Commercial use not permitted',
          action: 'Choose alternative font'
        };
      }
    }

    // Check modification
    if (modification && !rules.modification) {
      return {
        allowed: false,
        reason: 'Font modification not permitted under this license',
        action: 'Choose OFL-licensed font'
      };
    }

    // All checks passed
    return {
      allowed: true,
      license: font.license,
      restrictions: {
        attribution: rules.attribution,
        shareAlike: font.license === 'SIL OFL'
      },
      message: `${font.name} (${font.license}) - ${commercialUse ? 'Commercial use allowed' : 'Personal use'}`
    };
  }

  /**
   * Retrieve complete font database
   * @returns {Array} All font entries
   */
  getAllFonts() {
    return this.fonts.map(font => ({
      name: font.name,
      cssFamily: font.cssFamily,
      category: font.category,
      popularity: font.popularity,
      license: font.license,
      status: font.status
    }));
  }

  /**
   * Filter fonts by category
   * @param {string} category - Font category
   * @returns {Array} Filtered fonts
   */
  getFontsByCategory(category) {
    return this.fonts
      .filter(font => font.category.toLowerCase() === category.toLowerCase())
      .map(font => ({
        name: font.name,
        cssFamily: font.cssFamily,
        popularity: font.popularity,
        bestFor: font.bestFor,
        license: font.license
      }));
  }

  /**
   * Side-by-side comparison of multiple fonts
   * @param {Array<string>} fontNames - Names of fonts to compare
   * @returns {Object} Comparison result
   */
  compareFonts(fontNames) {
    const fonts = fontNames.map(name => this.getFontDetails(name)).filter(Boolean);
    
    if (fonts.length < 2) {
      return { error: 'Please provide at least 2 valid font names for comparison' };
    }

    return {
      fonts: fonts.map(f => ({
        name: f.name,
        category: f.category,
        style: f.style,
        weights: f.weights.length,
        variableFont: f.variableFont,
        license: f.license,
        popularity: f.popularity,
        bestFor: f.bestFor
      })),
      recommendation: fonts.reduce((prev, curr) => 
        prev.popularity >= curr.popularity ? prev : curr
      ).name + ' has the highest popularity rating'
    };
  }

  /**
   * Get optimization recommendations for web deployment
   * @param {string} fontName - Font name
   * @param {Object} context - Performance context
   * @returns {Object} Performance advice
   */
  getPerformanceTips(fontName, context = {}) {
    const font = this.getFontDetails(fontName);
    if (!font) return { error: 'Font not found' };

    const {
      target = 'web',
      audience = 'global',
      connection = 'fast'
    } = context;

    const tips = [];

    // CDN recommendation
    if (font.sources.googleFonts && connection === 'fast') {
      tips.push({
        type: 'cdn',
        priority: 'high',
        advice: 'Use Google Fonts CDN for optimal global delivery',
        implementation: this._generateGoogleFontsCSS(font, [400, 700], 'swap')
      });
    }

    // For Iran audience
    if (audience === 'iran' && connection === 'slow') {
      tips.push({
        type: 'hosting',
        priority: 'high',
        advice: 'Consider self-hosting or using Iranian CDN for better local performance',
        reason: 'Google Fonts may be slow or blocked in Iran'
      });
    }

    // Variable font recommendation
    if (font.variableFont) {
      tips.push({
        type: 'optimization',
        priority: 'medium',
        advice: 'Use variable font to reduce file size and increase flexibility',
        savings: '~30-50% reduction in total font file size'
      });
    }

    // Font display
    tips.push({
      type: 'css',
      priority: 'high',
      advice: 'Always use font-display: swap to prevent invisible text during loading'
    });

    // Subset recommendation
    if (target === 'web') {
      tips.push({
        type: 'optimization',
        priority: 'medium',
        advice: 'Subset fonts to include only required characters (Latin + Arabic/Persian)',
        savings: '~40-60% reduction in file size'
      });
    }

    // Preload hint
    tips.push({
      type: 'html',
      priority: 'medium',
      advice: 'Add preload hint for critical font weights',
      implementation: `<link rel="preload" href="font-url.woff2" as="font" type="font/woff2" crossorigin>`
    });

    return {
      font: fontName,
      context,
      tips,
      estimatedSize: this._estimateFontSize(font),
      loadStrategy: this._recommendLoadStrategy(font, connection)
    };
  }

  /**
   * Estimate font file size
   * @private
   */
  _estimateFontSize(font) {
    const baseSize = 50; // KB per weight
    const avgWeights = Math.min(font.weights.length, 3);
    return `${baseSize * avgWeights}-${baseSize * avgWeights * 1.5} KB`;
  }

  /**
   * Recommend loading strategy
   * @private
   */
  _recommendLoadStrategy(font, connection) {
    if (connection === 'slow') {
      return {
        strategy: 'critical-first',
        description: 'Load only Regular and Bold weights initially, lazy-load others',
        weights: [400, 700]
      };
    }
    
    if (font.variableFont) {
      return {
        strategy: 'variable-single',
        description: 'Load single variable font file for all weights',
        weights: ['variable']
      };
    }

    return {
      strategy: 'standard',
      description: 'Load all required weights with preload hints',
      weights: [400, 500, 600, 700]
    };
  }

  /**
   * Get bilingual font pairings
   * @param {Object} options - Pairing options
   * @returns {Array} Suggested pairings
   */
  getBilingualPairings(options = {}) {
    const {
      persianStyle = 'modern',
      latinStyle = 'geometric',
      useCase = 'general'
    } = options;

    const persianFonts = this.fonts.filter(f => f.bilingual && f.status === 'active');
    
    const pairings = [
      {
        persian: 'Vazirmatn',
        latin: 'Roboto',
        rationale: 'Both are modern, geometric sans-serifs with excellent readability',
        useCases: ['UI', 'web apps', 'dashboards']
      },
      {
        persian: 'Estedad',
        latin: 'Inter',
        rationale: 'Optimized for screen readability with similar x-heights',
        useCases: ['bilingual UI', 'documentation']
      },
      {
        persian: 'Sahel',
        latin: 'Open Sans',
        rationale: 'Friendly, approachable pair for casual interfaces',
        useCases: ['marketing', 'casual UI']
      },
      {
        persian: 'Amiri',
        latin: 'Times New Roman',
        rationale: 'Classical pairing for literary and academic content',
        useCases: ['books', 'academic papers']
      },
      {
        persian: 'Lalezar',
        latin: 'Oswald',
        rationale: 'Bold display pair for headlines and posters',
        useCases: ['headlines', 'branding', 'posters']
      }
    ];

    return pairings;
  }
}

// Export for Node.js/CommonJS
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { PersianFontSkill, FONT_DATABASE };
}

// Export for ES modules
if (typeof window !== 'undefined') {
  window.PersianFontSkill = PersianFontSkill;
}

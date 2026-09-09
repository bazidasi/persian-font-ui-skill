"""
Persian Font Use Skill - Python Implementation

A comprehensive AI agent skill for intelligent Persian (Farsi) font selection,
integration, and optimization.
"""

import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict


@dataclass
class FontSource:
    """Font source URLs"""
    googleFonts: Optional[str] = None
    github: Optional[str] = None
    fontsource: Optional[str] = None
    jsdelivr: Optional[str] = None
    adobeFonts: Optional[str] = None
    fontiran: Optional[str] = None
    wrapper: Optional[str] = None
    kdeStore: Optional[str] = None
    noonFont: Optional[str] = None
    myFonts: Optional[str] = None
    arabicFonts: Optional[str] = None
    fontLibrary: Optional[str] = None
    cdnFonts: Optional[str] = None
    fontsAddict: Optional[str] = None
    fontSquirrel: Optional[str] = None
    amiriQuran: Optional[str] = None
    unpkg: Optional[str] = None


@dataclass
class Font:
    """Font metadata"""
    name: str
    cssFamily: str
    category: str
    style: str
    popularity: int
    bestFor: List[str]
    weights: List[str]
    license: str
    sources: Dict[str, str]
    variableFont: bool
    farsiDigits: bool
    bilingual: bool
    status: str


# Font database - 25 Persian fonts, kept in sync with src/persian-font-skill.js
FONT_DATABASE = [
    Font(
        name='Vazirmatn',
        cssFamily='Vazirmatn',
        category='sans-serif',
        style='Modern geometric, low contrast',
        popularity=5,
        bestFor=['UI', 'body text', 'web apps', 'dashboards'],
        weights=['Thin(100)', 'ExtraLight(200)', 'Light(300)', 'Regular(400)', 'Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Black(900)', 'Variable'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/specimen/Vazirmatn',
            'github': 'https://github.com/rastikerdar/vazirmatn',
            'fontsource': 'https://fontsource.org/fonts/vazirmatn',
        },
        variableFont=True,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Vazir',
        cssFamily='Vazir',
        category='sans-serif',
        style='Modern, based on DejaVu Sans',
        popularity=3,
        bestFor=['Legacy projects'],
        weights=['Thin', 'Light', 'Regular', 'Medium', 'Bold', 'Black'],
        license='SIL OFL',
        sources={
            'github': 'https://github.com/rastikerdar/vazir-font',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='archived'
    ),
    Font(
        name='Sahel',
        cssFamily='Sahel',
        category='sans-serif',
        style='Open, friendly, based on DejaVu Sans',
        popularity=4,
        bestFor=['UI', 'headings', 'Farsi-digit interfaces'],
        weights=['Regular', 'Bold', 'Black', 'Variable'],
        license='SIL OFL',
        sources={
            'github': 'https://github.com/rastikerdar/sahel-font',
            'jsdelivr': 'https://www.jsdelivr.com/package/npm/sahel-font',
        },
        variableFont=True,
        farsiDigits=True,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Samim',
        cssFamily='Samim',
        category='sans-serif',
        style='Modern, rounded humanist',
        popularity=2,
        bestFor=['Legacy UI'],
        weights=['Regular', 'Bold'],
        license='SIL OFL',
        sources={
            'github': 'https://github.com/rastikerdar/samim-font',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='discontinued'
    ),
    Font(
        name='Estedad',
        cssFamily='Estedad',
        category='sans-serif',
        style='Arabic–Latin sans, low contrast, screen-optimized',
        popularity=4,
        bestFor=['Web body text', 'bilingual UI'],
        weights=['Thin(100)', 'ExtraLight(200)', 'Light(300)', 'Regular(400)', 'Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Black(900)', 'Variable'],
        license='SIL OFL',
        sources={
            'github': 'https://github.com/aminabedi68/Estedad',
        },
        variableFont=True,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Shabnam',
        cssFamily='Shabnam',
        category='sans-serif',
        style='Clean humanist',
        popularity=2,
        bestFor=['Legacy UI', 'body'],
        weights=['Regular', 'Bold'],
        license='SIL OFL',
        sources={
            'github': 'https://github.com/rastikerdar/shabnam-font',
            'unpkg': 'https://app.unpkg.com/shabnam-font@5.0.0/files/dist',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='discontinued'
    ),
    Font(
        name='Tanha',
        cssFamily='Tanha',
        category='sans-serif',
        style='Single-weight display sans, based on Samim/Vazir',
        popularity=2,
        bestFor=['Headlines', 'short UI'],
        weights=['Regular'],
        license='SIL OFL',
        sources={
            'github': 'https://github.com/rastikerdar/tanha-font',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='discontinued'
    ),
    Font(
        name='Gandom',
        cssFamily='Gandom',
        category='serif',
        style='Based on Noto Serif',
        popularity=2,
        bestFor=['Reading', 'books'],
        weights=['Regular', 'Bold'],
        license='SIL OFL',
        sources={
            'github': 'https://github.com/rastikerdar/gandom-font',
            'jsdelivr': 'https://www.jsdelivr.com/package/npm/gandom-font',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='discontinued'
    ),
    Font(
        name='Parastoo',
        cssFamily='Parastoo',
        category='sans-serif',
        style='Refined modern Persian',
        popularity=4,
        bestFor=['Print & digital body', 'books'],
        weights=['Regular', 'Bold'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/specimen/Parastoo',
            'github': 'https://github.com/rastikerdar/parastoo-font',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Lalezar',
        cssFamily='Lalezar',
        category='display',
        style='Bold decorative, vintage Persian poster style',
        popularity=4,
        bestFor=['Headlines', 'posters', 'branding'],
        weights=['Regular'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/specimen/Lalezar',
            'adobeFonts': 'https://fonts.adobe.com/fonts/lalezar',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Noto Naskh Arabic',
        cssFamily='Noto Naskh Arabic',
        category='serif',
        style='Traditional Naskh, screen-optimized',
        popularity=4,
        bestFor=['Body text', 'long reading', 'apps'],
        weights=['Regular', 'Medium', 'SemiBold', 'Bold'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Noto Sans Arabic',
        cssFamily='Noto Sans Arabic',
        category='sans-serif',
        style='Unmodulated, neutral UI sans',
        popularity=4,
        bestFor=['UI', 'multilingual interfaces'],
        weights=['Thin', 'ExtraLight', 'Light', 'Regular', 'Medium', 'SemiBold', 'Bold', 'ExtraBold', 'Black'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/noto/specimen/Noto+Sans+Arabic',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Noto Kufi Arabic',
        cssFamily='Noto Kufi Arabic',
        category='display',
        style='Geometric Kufi, modern',
        popularity=3,
        bestFor=['Headings', 'signage', 'titles'],
        weights=['Thin(100)', 'ExtraLight(200)', 'Light(300)', 'Regular(400)', 'Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Black(900)', 'Variable'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/noto/specimen/Noto+Kufi+Arabic',
            'fontsource': 'https://fontsource.org/fonts/noto-kufi-arabic',
        },
        variableFont=True,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Amiri',
        cssFamily='Amiri',
        category='serif',
        style='Classical Naskh revival, calligraphic',
        popularity=4,
        bestFor=['Books', 'Quranic text', 'literary typesetting'],
        weights=['Regular', 'Bold', 'Italic', 'Bold Italic'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/specimen/Amiri',
            'amiriQuran': 'https://fonts.google.com/specimen/Amiri+Quran',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Markazi Text',
        cssFamily='Markazi Text',
        category='serif',
        style='Open, clear Naskh with compact stance',
        popularity=3,
        bestFor=['Body text', 'books', 'magazines'],
        weights=['Regular', 'Medium', 'SemiBold', 'Bold'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/specimen/Markazi+Text',
            'fontSquirrel': 'https://www.fontsquirrel.com/fonts/markazi-text',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Gulzar',
        cssFamily='Gulzar',
        category='nastaliq',
        style='Contemporary typographic Nasta\'liq + Latin',
        popularity=3,
        bestFor=['Urdu/Persian Nasta\'liq reading', 'literature'],
        weights=['Regular'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/specimen/Gulzar',
            'github': 'https://github.com/googlefonts/Gulzar',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Baloo Bhaijaan 2',
        cssFamily='Baloo Bhaijaan 2',
        category='display',
        style='Rounded, playful, friendly',
        popularity=3,
        bestFor=['Children\'s content', 'casual UI', 'marketing'],
        weights=['Medium(500)', 'SemiBold(600)', 'Bold(700)', 'ExtraBold(800)', 'Variable'],
        license='SIL OFL',
        sources={
            'googleFonts': 'https://fonts.google.com/specimen/Baloo+Bhaijaan+2',
        },
        variableFont=True,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='IRANSans',
        cssFamily='IRANSans',
        category='sans-serif',
        style='Modern Persian humanist sans',
        popularity=5,
        bestFor=['Corporate UI', 'web', 'body'],
        weights=['Light', 'Regular', 'Medium', 'Bold', 'Black'],
        license='Commercial',
        sources={
            'fontiran': 'https://fontiran.com',
            'wrapper': 'https://github.com/akiarostami/iransans',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='commercial'
    ),
    Font(
        name='IranNastaliq',
        cssFamily='IranNastaliq',
        category='nastaliq',
        style='Cascading calligraphic Nasta\'liq',
        popularity=3,
        bestFor=['Poetry', 'decorative headlines', 'literary'],
        weights=['Regular'],
        license='Free Distribution',
        sources={
            'github': 'https://github.com/farsi-fonts/fonts-irannastaliq',
            'kdeStore': 'https://store.kde.org/p/2304537',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=False,
        status='active'
    ),
    Font(
        name='Tahrir',
        cssFamily='Tahrir',
        category='serif',
        style='Iranian-Arabic Naskh hybrid, optimized gray texture',
        popularity=3,
        bestFor=['Newspapers', 'body text', 'print'],
        weights=['Light', 'Regular', 'Medium', 'SemiBold', 'Bold', 'Black'],
        license='Proprietary',
        sources={
            'noonFont': 'https://noonfont.com/fonts/tahrir',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
    Font(
        name='Nazanin',
        cssFamily='Nazanin',
        category='serif',
        style='Traditional Persian display lettering',
        popularity=3,
        bestFor=['Documents', 'books', 'newspapers'],
        weights=['Light', 'Bold'],
        license='Free Personal',
        sources={
            'myFonts': 'https://www.myfonts.com/collections/nazanin-lt-font-linotype',
            'github': 'https://github.com/rahatool/persian-fonts',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='legacy'
    ),
    Font(
        name='Lotus',
        cssFamily='Lotus',
        category='display',
        style='Compact calligraphic, ornamental',
        popularity=2,
        bestFor=['Titles', 'decorative'],
        weights=['Regular', 'Bold'],
        license='Free Personal',
        sources={
            'arabicFonts': 'https://arabicfonts.net/fonts/b-lotus-regular',
            'github': 'https://github.com/rahatool/persian-fonts',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='legacy'
    ),
    Font(
        name='Titr',
        cssFamily='Titr',
        category='display',
        style='Heavy bold headline',
        popularity=3,
        bestFor=['Headlines', 'titles', 'posters'],
        weights=['Bold'],
        license='Free Personal',
        sources={
            'fontLibrary': 'https://fontlibrary.org/en/font/titr',
            'github': 'https://github.com/rahatool/persian-fonts',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='legacy'
    ),
    Font(
        name='Yekan',
        cssFamily='Yekan',
        category='sans-serif',
        style='Calm modern sans, rounded movement',
        popularity=3,
        bestFor=['UI labels', 'packaging', 'wayfinding'],
        weights=['Regular', 'Bold'],
        license='Free Personal',
        sources={
            'cdnFonts': 'https://www.cdnfonts.com/iranian-sans.font',
            'fontsAddict': 'https://www.fontsaddict.com/font/b-yekan.html',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='legacy'
    ),
    Font(
        name='Iranian Sans',
        cssFamily='Iranian Sans',
        category='sans-serif',
        style='Open-source Persian sans',
        popularity=2,
        bestFor=['Open-source web/desktop'],
        weights=['Regular(400)', 'ExtraBold(800)'],
        license='SIL OFL',
        sources={
            'fontLibrary': 'https://fontlibrary.org/en/font/iranian-sans',
            'github': 'https://github.com/font-store/font-Iranian',
        },
        variableFont=False,
        farsiDigits=False,
        bilingual=True,
        status='active'
    ),
]


class PersianFontSkill:
    """
    Persian Font Use Skill - Main class for Persian font recommendation and integration
    """
    
    def __init__(self):
        self.fonts = FONT_DATABASE
    
    # snake_case aliases (as documented in the README) -> internal camelCase keys
    _OPTION_ALIASES = {
        'use_case': 'useCase',
        'license_type': 'license',
        'variable_font': 'variableFont',
        'farsi_digits': 'farsiDigits',
        'commercial_use': 'commercialUse',
        'persian_style': 'persianStyle',
        'latin_style': 'latinStyle',
    }

    @classmethod
    def _merge_options(cls, options: Optional[Dict[str, Any]],
                       kwargs: Dict[str, Any]) -> Dict[str, Any]:
        """Merge an options dict and keyword arguments into one options dict.

        Supports both calling styles:
            recommend({'useCase': 'web-ui'})          # dict style
            recommend(use_case='web-ui')              # documented kwargs style
        and maps license value aliases such as 'free' to 'open-source'.
        """
        merged = dict(options) if options else {}
        for key, value in kwargs.items():
            merged[cls._OPTION_ALIASES.get(key, key)] = value
        if merged.get('license') in ('free', 'opensource', 'oss'):
            merged['license'] = 'open-source'
        return merged
    
    def recommend(self, options: Dict[str, Any] = None, **kwargs) -> Dict[str, Any]:
        """
        Get intelligent font recommendations based on project requirements
        
        Args:
            options: Recommendation options including:
                - useCase: 'web-ui', 'body-reading', 'headlines', 'calligraphy', 'legacy', 'bilingual'
                - license: 'open-source', 'commercial', 'any'
                - style: 'sans-serif', 'serif', 'display', 'nastaliq', 'any'
                - weights: List of required font weights
                - variableFont: Prefer variable fonts
                - farsiDigits: Need Persian numerals
                - bilingual: Latin script support needed
        
        Returns:
            Font recommendation result with primary choice and alternatives
        """
        options = self._merge_options(options, kwargs)
        
        use_case = options.get('useCase', 'web-ui')
        license_type = options.get('license', 'any')
        style = options.get('style', 'any')
        weights = options.get('weights', [])
        variable_font = options.get('variableFont', False)
        farsi_digits = options.get('farsiDigits', False)
        bilingual = options.get('bilingual', True)
        
        # Filter fonts based on criteria
        candidates = []
        for font in self.fonts:
            # License filter
            if license_type != 'any':
                if license_type == 'open-source' and font.license != 'SIL OFL':
                    continue
                if license_type == 'commercial' and font.license == 'SIL OFL':
                    continue
            
            # Style filter
            if style != 'any' and font.category != style:
                continue
            
            # Farsi digits filter
            if farsi_digits and not font.farsiDigits:
                continue
            
            # Status filter
            if use_case != 'legacy' and font.status in ['discontinued', 'archived']:
                continue
            
            candidates.append(font)
        
        # Score and sort by use case match
        scored_candidates = []
        for font in candidates:
            score = self._calculate_score(font, use_case, variable_font, bilingual)
            scored_candidates.append((score, font))
        
        scored_candidates.sort(key=lambda x: x[0], reverse=True)
        
        # Return top recommendations
        primary = scored_candidates[0][1] if scored_candidates else None
        alternatives = [
            {
                'name': f.name,
                'cssFamily': f.cssFamily,
                'category': f.category,
                'license': f.license
            }
            for _, f in scored_candidates[1:4]
        ]
        
        return {
            'primary': self._font_to_dict(primary) if primary else None,
            'alternatives': alternatives,
            'reasoning': self._generate_reasoning(primary, use_case),
            'totalMatches': len(scored_candidates)
        }
    
    def _calculate_score(self, font: Font, use_case: str, 
                         variable_font: bool, bilingual: bool) -> int:
        """Calculate relevance score for a font"""
        score = font.popularity * 20  # Base score from popularity
        
        # Use case matching
        use_case_map = {
            'web-ui': ['UI', 'web apps', 'dashboards'],
            'body-reading': ['body text', 'books', 'reading'],
            'headlines': ['Headlines', 'posters', 'titles'],
            'calligraphy': ['Poetry', 'literary', 'Nasta\'liq'],
            'legacy': ['Documents', 'newspapers'],
            'bilingual': ['bilingual', 'multilingual']
        }
        
        target_uses = use_case_map.get(use_case, [])
        for target in target_uses:
            if any(target.lower() in best.lower() for best in font.bestFor):
                score += 30
        
        # Variable font bonus
        if variable_font and font.variableFont:
            score += 25
        
        # Bilingual bonus
        if bilingual and font.bilingual:
            score += 10
        
        # Active status bonus
        if font.status == 'active':
            score += 15
        
        return score
    
    def _generate_reasoning(self, font: Optional[Font], use_case: str) -> str:
        """Generate reasoning for recommendation"""
        if not font:
            return 'No suitable font found for the given criteria.'
        
        return (f"Recommended {font.name} for {use_case} because it's optimized for "
                f"{', '.join(font.bestFor[:2])}. License: {font.license}. "
                f"Available in {len(font.weights)} weights.")
    
    def get_font_details(self, font_name: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve comprehensive font information
        
        Args:
            font_name: Name of the font
            
        Returns:
            Font details or None if not found
        """
        for font in self.fonts:
            if (font.name.lower() == font_name.lower() or 
                font.cssFamily.lower() == font_name.lower()):
                return self._font_to_dict(font)
        return None
    
    def generate_css(self, font_name: str, options: Dict[str, Any] = None, **kwargs) -> str:
        """
        Generate CSS integration code
        
        Args:
            font_name: Target font name
            options: CSS generation options including:
                - method: 'google-fonts', 'jsdelivr', 'self-hosted', 'fontsource'
                - weights: List of font weights to include
                - display: 'swap', 'block', 'fallback', 'optional'
                - path: For self-hosted (local path)
        
        Returns:
            CSS code string
        """
        options = self._merge_options(options, kwargs)
        
        font = None
        for f in self.fonts:
            if f.name.lower() == font_name.lower():
                font = f
                break
        
        if not font:
            return f"/* Font '{font_name}' not found */"
        
        method = options.get('method', 'google-fonts')
        weights = options.get('weights', [400, 700])
        display = options.get('display', 'swap')
        path = options.get('path', '/fonts/')
        if method == 'fontsource-npm':
            method = 'fontsource'
        
        if method == 'google-fonts':
            return self._generate_google_fonts_css(font, weights, display)
        elif method == 'jsdelivr':
            return self._generate_jsdelivr_css(font, weights, display)
        elif method == 'self-hosted':
            return self._generate_self_hosted_css(font, weights, display, path)
        elif method == 'fontsource':
            return self._generate_fontsource_css(font, weights)
        elif method == 'variable':
            return self._generate_variable_css(font, display)
        else:
            return f"/* Unknown method: {method} */"
    
    def _generate_google_fonts_css(self, font: Font, weights: List[int], 
                                    display: str) -> str:
        """Generate Google Fonts CSS"""
        if 'googleFonts' not in font.sources:
            return f"/* {font.name} is not available on Google Fonts */"
        
        weight_param = ','.join(map(str, weights))
        encoded_name = font.name.replace(' ', '+')
        return (f"@import url('https://fonts.googleapis.com/css2?family="
                f"{encoded_name}:wght@{weight_param}&display={display}');")
    
    def _generate_jsdelivr_css(self, font: Font, weights: List[int], 
                                display: str) -> str:
        """Generate jsDelivr CDN CSS"""
        package_name = font.name.lower().replace(' ', '-')
        css = f"/* {font.name} via jsDelivr CDN */\n"
        
        for weight in weights:
            file_name = f"{font.name}-{self._weight_to_file_name(weight)}.woff2"
            css += (f"@font-face {{\n"
                    f"  font-family: '{font.cssFamily}';\n"
                    f"  src: url('https://cdn.jsdelivr.net/npm/{package_name}"
                    f"@latest/dist/{file_name}') format('woff2');\n"
                    f"  font-weight: {weight};\n"
                    f"  font-display: {display};\n"
                    f"}}\n\n")
        
        return css
    
    def _generate_self_hosted_css(self, font: Font, weights: List[int], 
                                   display: str, path: str) -> str:
        """Generate self-hosted @font-face CSS"""
        css = f"/* {font.name} - Self-hosted */\n"
        
        for weight in weights:
            file_name = f"{font.name}-{self._weight_to_file_name(weight)}"
            css += (f"@font-face {{\n"
                    f"  font-family: '{font.cssFamily}';\n"
                    f"  src: url('{path}{file_name}.woff2') format('woff2'),\n"
                    f"       url('{path}{file_name}.woff') format('woff');\n"
                    f"  font-weight: {weight};\n"
                    f"  font-display: {display};\n"
                    f"}}\n\n")
        
        return css
    
    def _generate_fontsource_css(self, font: Font, weights: List[int]) -> str:
        """Generate Fontsource import CSS"""
        if 'fontsource' not in font.sources:
            return f"/* {font.name} is not available on Fontsource */"
        
        css = f"/* {font.name} via Fontsource */\n"
        for weight in weights:
            package = font.name.lower().replace(' ', '-')
            css += f"import '@fontsource/{package}/{weight}.css';\n"
        
        return css
    
    def _generate_variable_css(self, font: Font, display: str) -> str:
        """Generate variable font CSS (single file, all weights)"""
        if not font.variableFont:
            return f"/* {font.name} does not offer a variable font - use a static method instead */"
        
        if 'googleFonts' in font.sources:
            encoded_name = font.name.replace(' ', '+')
            return (f"/* {font.name} - Variable font via Google Fonts (single file, all weights) */\n"
                    f"@import url('https://fonts.googleapis.com/css2?family="
                    f"{encoded_name}:wght@100..900&display={display}');\n\n"
                    f":root {{\n  font-variation-settings: 'wght' 400; /* 100-900 supported */\n}}")
        
        return (f"/* {font.name} - Self-hosted variable font */\n"
                f"@font-face {{\n"
                f"  font-family: '{font.cssFamily}';\n"
                f"  src: url('/fonts/{font.name}-Variable.woff2') format('woff2-variations');\n"
                f"  font-weight: 100 900;\n"
                f"  font-display: {display};\n}}")
    
    def _weight_to_file_name(self, weight: int) -> str:
        """Convert weight number to filename format"""
        weight_map = {
            100: 'thin',
            200: 'extralight',
            300: 'light',
            400: 'regular',
            500: 'medium',
            600: 'semibold',
            700: 'bold',
            800: 'extrabold',
            900: 'black'
        }
        return weight_map.get(weight, 'regular')
    
    def check_license(self, font_name: str, usage: Dict[str, bool] = None, **kwargs) -> Dict[str, Any]:
        """
        Verify licensing compliance
        
        Args:
            font_name: Font to check
            usage: Usage requirements including:
                - commercialUse: boolean
                - modification: boolean
                - distribution: boolean
                - attribution: boolean
        
        Returns:
            License compliance result
        """
        usage = self._merge_options(usage, kwargs)
        
        font = None
        for f in self.fonts:
            if f.name.lower() == font_name.lower():
                font = f
                break
        
        if not font:
            return {'allowed': False, 'reason': f"Font '{font_name}' not found"}
        
        commercial_use = usage.get('commercialUse', False)
        modification = usage.get('modification', False)
        
        license_rules = {
            'SIL OFL': {
                'commercialUse': True,
                'modification': True,
                'distribution': True,
                'attribution': 'recommended'
            },
            'Commercial': {
                'commercialUse': 'paid',
                'modification': False,
                'distribution': False,
                'attribution': 'required'
            },
            'Free Personal': {
                'commercialUse': 'verify',
                'modification': False,
                'distribution': False,
                'attribution': 'required'
            },
            'Free Distribution': {
                'commercialUse': True,
                'modification': False,
                'distribution': True,
                'attribution': 'required'
            },
            'Proprietary': {
                'commercialUse': 'verify',
                'modification': False,
                'distribution': False,
                'attribution': 'required'
            }
        }
        
        rules = license_rules.get(font.license)
        if not rules:
            return {'allowed': False, 'reason': 'Unknown license type'}
        
        # Check commercial use
        if commercial_use:
            if rules['commercialUse'] == 'paid':
                return {
                    'allowed': False,
                    'reason': f"Requires commercial license from {font.sources.get('fontiran', 'vendor')}",
                    'action': 'Purchase license'
                }
            if rules['commercialUse'] == 'verify':
                return {
                    'allowed': False,
                    'reason': 'Commercial use requires verification - check specific license terms',
                    'action': 'Review license agreement'
                }
            if not rules['commercialUse']:
                return {
                    'allowed': False,
                    'reason': 'Commercial use not permitted',
                    'action': 'Choose alternative font'
                }
        
        # Check modification
        if modification and not rules['modification']:
            return {
                'allowed': False,
                'reason': 'Font modification not permitted under this license',
                'action': 'Choose OFL-licensed font'
            }
        
        # All checks passed
        return {
            'allowed': True,
            'license': font.license,
            'restrictions': {
                'attribution': rules['attribution'],
                'shareAlike': font.license == 'SIL OFL'
            },
            'message': f"{font.name} ({font.license}) - {'Commercial use allowed' if commercial_use else 'Personal use'}"
        }
    
    def get_all_fonts(self) -> List[Dict[str, Any]]:
        """Retrieve complete font database"""
        return [
            {
                'name': f.name,
                'cssFamily': f.cssFamily,
                'category': f.category,
                'popularity': f.popularity,
                'license': f.license,
                'status': f.status
            }
            for f in self.fonts
        ]
    
    def get_fonts_by_category(self, category: str) -> List[Dict[str, Any]]:
        """Filter fonts by category"""
        return [
            {
                'name': f.name,
                'cssFamily': f.cssFamily,
                'popularity': f.popularity,
                'bestFor': f.bestFor,
                'license': f.license
            }
            for f in self.fonts if f.category == category
        ]
    
    def compare_fonts(self, font_names: List[str]) -> Dict[str, Any]:
        """
        Side-by-side comparison of multiple fonts
        
        Args:
            font_names: Names of fonts to compare
        
        Returns:
            Comparison result
        """
        fonts = []
        for name in font_names:
            for f in self.fonts:
                if f.name.lower() == name.lower():
                    fonts.append(f)
                    break
        
        if len(fonts) < 2:
            return {'error': 'Please provide at least 2 valid font names for comparison'}
        
        most_popular = max(fonts, key=lambda f: f.popularity)
        
        return {
            'fonts': [
                {
                    'name': f.name,
                    'category': f.category,
                    'style': f.style,
                    'weights': len(f.weights),
                    'variableFont': f.variableFont,
                    'license': f.license,
                    'popularity': f.popularity,
                    'bestFor': f.bestFor
                }
                for f in fonts
            ],
            'recommendation': f"{most_popular.name} has the highest popularity rating"
        }
    
    def get_performance_tips(self, font_name: str, context: Dict[str, str] = None, **kwargs) -> Dict[str, Any]:
        """
        Get optimization recommendations for web deployment
        
        Args:
            font_name: Font name
            context: Performance context including:
                - target: 'web', 'print', etc.
                - audience: 'global', 'iran', etc.
                - connection: 'fast', 'slow', etc.
        
        Returns:
            Performance advice
        """
        context = self._merge_options(context, kwargs)
        
        font = None
        for f in self.fonts:
            if f.name.lower() == font_name.lower():
                font = f
                break
        
        if not font:
            return {'error': 'Font not found'}
        
        target = context.get('target', 'web')
        audience = context.get('audience', 'global')
        connection = context.get('connection', 'fast')
        
        tips = []
        
        # CDN recommendation
        if 'googleFonts' in font.sources and connection == 'fast':
            tips.append({
                'type': 'cdn',
                'priority': 'high',
                'advice': 'Use Google Fonts CDN for optimal global delivery'
            })
        
        # For Iran audience
        if audience == 'iran' and connection == 'slow':
            tips.append({
                'type': 'hosting',
                'priority': 'high',
                'advice': 'Consider self-hosting or using Iranian CDN for better local performance',
                'reason': 'Google Fonts may be slow or blocked in Iran'
            })
        
        # Variable font recommendation
        if font.variableFont:
            tips.append({
                'type': 'optimization',
                'priority': 'medium',
                'advice': 'Use variable font to reduce file size and increase flexibility',
                'savings': '~30-50% reduction in total font file size'
            })
        
        # Font display
        tips.append({
            'type': 'css',
            'priority': 'high',
            'advice': 'Always use font-display: swap to prevent invisible text during loading'
        })
        
        # Subset recommendation
        if target == 'web':
            tips.append({
                'type': 'optimization',
                'priority': 'medium',
                'advice': 'Subset fonts to include only required characters (Latin + Arabic/Persian)',
                'savings': '~40-60% reduction in file size'
            })
        
        # Preload hint
        tips.append({
            'type': 'html',
            'priority': 'medium',
            'advice': 'Add preload hint for critical font weights',
            'implementation': '<link rel="preload" href="font-url.woff2" as="font" type="font/woff2" crossorigin>'
        })
        
        return {
            'font': font_name,
            'context': context,
            'tips': tips,
            'estimatedSize': self._estimate_font_size(font),
            'loadStrategy': self._recommend_load_strategy(font, connection)
        }
    
    def _estimate_font_size(self, font: Font) -> str:
        """Estimate font file size"""
        base_size = 50  # KB per weight
        avg_weights = min(len(font.weights), 3)
        return f"{base_size * avg_weights}-{base_size * avg_weights * 1.5} KB"
    
    def _recommend_load_strategy(self, font: Font, connection: str) -> Dict[str, Any]:
        """Recommend loading strategy"""
        if connection == 'slow':
            return {
                'strategy': 'critical-first',
                'description': 'Load only Regular and Bold weights initially, lazy-load others',
                'weights': [400, 700]
            }
        
        if font.variableFont:
            return {
                'strategy': 'variable-single',
                'description': 'Load single variable font file for all weights',
                'weights': ['variable']
            }
        
        return {
            'strategy': 'standard',
            'description': 'Load all required weights with preload hints',
            'weights': [400, 500, 600, 700]
        }
    
    def get_bilingual_pairings(self, options: Dict[str, str] = None, **kwargs) -> List[Dict[str, Any]]:
        """
        Get bilingual font pairings
        
        Args:
            options: Pairing options
        
        Returns:
            Suggested pairings
        """
        pairings = [
            {
                'persian': 'Vazirmatn',
                'latin': 'Roboto',
                'rationale': 'Both are modern, geometric sans-serifs with excellent readability',
                'useCases': ['UI', 'web apps', 'dashboards']
            },
            {
                'persian': 'Estedad',
                'latin': 'Inter',
                'rationale': 'Optimized for screen readability with similar x-heights',
                'useCases': ['bilingual UI', 'documentation']
            },
            {
                'persian': 'Sahel',
                'latin': 'Open Sans',
                'rationale': 'Friendly, approachable pair for casual interfaces',
                'useCases': ['marketing', 'casual UI']
            },
            {
                'persian': 'Amiri',
                'latin': 'Times New Roman',
                'rationale': 'Classical pairing for literary and academic content',
                'useCases': ['books', 'academic papers']
            },
            {
                'persian': 'Lalezar',
                'latin': 'Oswald',
                'rationale': 'Bold display pair for headlines and posters',
                'useCases': ['headlines', 'branding', 'posters']
            }
        ]
        
        return pairings
    
    def _font_to_dict(self, font: Font) -> Dict[str, Any]:
        """Convert Font dataclass to dictionary"""
        return asdict(font)


# Example usage
if __name__ == '__main__':
    font_skill = PersianFontSkill()
    
    # Test recommendation
    print("=== Font Recommendation ===")
    rec = font_skill.recommend({
        'useCase': 'web-ui',
        'license': 'open-source',
        'variableFont': True
    })
    print(f"Primary: {rec['primary']['name']}")
    print(f"Reasoning: {rec['reasoning']}")
    print(f"Alternatives: {[a['name'] for a in rec['alternatives']]}")
    
    # Test CSS generation
    print("\n=== CSS Generation ===")
    css = font_skill.generate_css('Vazirmatn', {
        'method': 'google-fonts',
        'weights': [400, 700]
    })
    print(css)
    
    # Test license check
    print("\n=== License Check ===")
    license_result = font_skill.check_license('IRANSans', {
        'commercialUse': True
    })
    print(f"Allowed: {license_result['allowed']}")
    print(f"Reason: {license_result.get('reason', 'N/A')}")
    
    # Test performance tips
    print("\n=== Performance Tips ===")
    tips = font_skill.get_performance_tips('Vazirmatn', {
        'audience': 'iran',
        'connection': 'slow'
    })
    for tip in tips['tips']:
        print(f"- {tip['advice']}")

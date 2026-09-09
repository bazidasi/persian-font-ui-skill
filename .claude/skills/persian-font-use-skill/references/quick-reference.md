# Persian Font Quick Reference

Compact lookup tables for the most common decisions. Full data lives in
`data/*.csv`; query it with `scripts/search.py`.

## Font Categories (25 fonts)

| Category | Fonts | Use For |
|----------|-------|---------|
| Sans-serif | Vazirmatn, Sahel, Samim, Estedad, Shabnam, Parastoo, Tanha, Gandom, Yekan, Iranian Sans, IRANSans (paid), Vazir (archived) | UI, dashboards, apps |
| Serif / Naskh | Amiri, Noto Naskh Arabic, Markazi Text | Books, long reading |
| Display | Lalezar, Noto Kufi Arabic, Baloo Bhaijaan 2, Titr, Lotus (legacy) | Headlines, posters |
| Nasta'liq | IranNastaliq, Gulzar | Poetry, calligraphy |
| Other | Noto Sans Arabic, Tahrir (commercial LT), Nazanin (legacy) | Specialized |

## Use Case Matrix

| Use Case | Primary | Alternatives | License |
|----------|---------|--------------|---------|
| Modern Web UI | Vazirmatn | Sahel, Estedad | OFL |
| Dashboard | Vazirmatn | IRANSans, Sahel-FD | OFL/Commercial |
| Long-form Reading | Amiri | Noto Naskh, Markazi Text | OFL |
| Headlines/Posters | Lalezar | Noto Kufi, Titr | OFL/Legacy |
| Poetry/Calligraphy | IranNastaliq | Gulzar | Free/OFL |
| Corporate (Iran) | IRANSans | Vazirmatn | Commercial/OFL |
| Bilingual UI | Vazirmatn | Estedad, Noto Sans Arabic | OFL |
| E-commerce | Vazirmatn | Sahel, Estedad | OFL |
| Blog/Magazine | Markazi Text | Vazirmatn, Noto Naskh | OFL |
| Children's App | Baloo Bhaijaan 2 | Lalezar, Vazirmatn | OFL |
| Quranic Text | Amiri Quran | Amiri | OFL |
| Mobile App | Vazirmatn | Estedad, Noto Naskh | OFL |

## Integration Methods

| Method | Setup | Performance | When |
|--------|-------|-------------|------|
| google-fonts | 1 min | Excellent | Default choice |
| jsdelivr | 2 min | Very Good | GitHub fonts, avoid Google |
| self-hosted | 10 min | Best | Strict CSP, Iran audience |
| fontsource-npm | 3 min | Excellent | React/Vue/Angular |
| variable | 1 min | Best | Modern browsers only |
| system-stack | 0 min | Fastest | Fallback stack always |

## Performance Checklist (in priority order)

1. `font-display: swap` - always
2. `preconnect` to fonts.googleapis.com + fonts.gstatic.com
3. WOFF2 format first in `src:`
4. Subset to Arabic block + Persian digits + ZWNJ + Latin
5. Preload only above-the-fold weights
6. Load max 2-3 weights (400, 700)
7. Long-lived immutable cache headers
8. Self-host or mirror when audience is in Iran

## License Summary

| License | Fonts | Commercial | Modify |
|---------|-------|------------|--------|
| SIL OFL 1.1 | Most open fonts (18) | Yes | Yes |
| Commercial | IRANSans, IRANSansX, Tahrir LT, Nazanin LT | Paid | No |
| Free Personal | B Nazanin, B Lotus, B Titr, B Yekan | Verify | No |
| Free Distribution | IranNastaliq | Yes | No |

## Default Fallbacks

```css
/* Modern UI */
font-family: 'Vazirmatn', Tahoma, Arial, sans-serif;
/* Reading */
font-family: 'Amiri', 'Noto Naskh Arabic', serif;
/* Headlines */
font-family: 'Lalezar', 'Noto Kufi Arabic', sans-serif;
```

<div dir="rtl">

[English](README.md) | **فارسی**

# Persian Font Use Skill 🇮🇷✨

**هوشمندی تایپوگرافی فارسیِ مبتنی بر هوش مصنوعی برای وب و موبایل.** پایگاه داده‌ی محلی و قابل جست‌وجو شامل ۲۵ فونت فارسی، ۱۲ کاربرد، ۶ روش یکپارچه‌سازی، ۱۰ بهینه‌سازی کارایی و ۹ نوع مجوز. به‌صورت یک مهارت/گردش‌کار برای دستیارهای کدنویسی مبتنی بر هوش مصنوعی (Claude Code، Windsurf، Cursor و غیره) کار می‌کند.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.x](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/downloads/)
[![Fonts](https://img.shields.io/badge/fonts-25%20Persian-green.svg)](https://github.com/bazidasi/persian-font-ui-skill)

## پیش‌نمایش

![نمونه تایپوگرافی فارسی](docs/typography-specimen.png)

## 🎯 معرفی کلی

مهارت **Persian Font Use** به عامل‌های هوشمند (AI Agents) توانایی تصمیم‌گیری هوشمند در حوزه‌ی تایپوگرافی فارسی را می‌دهد:

- **پایگاه داده‌ی قابل جست‌وجوی فونت‌ها** — ۲۵ فونت در دسته‌های سانس‌سریف، سریف، نمایشی و نستعلیق
- **الگوهای کاربرد** — ۱۲ الگوی آماده برای داشبورد، کتاب، تیتر، شعر و غیره
- **قطعه‌کدهای یکپارچه‌سازی CSS** — ۶ روش (گوگل فونتس، jsDelivr، میزبانی محلی، Fontsource NPM، فونت متغیر)
- **بهینه‌سازی‌های کارایی** — ۱۰ تکنیک برای بارگذاری سریع فونت
- **انطباق مجوز** — ۹ نوع مجوز (OFL، تجاری، میراثی) با حقوق استفاده‌ی شفاف
- **موتور جست‌وجوی BM25** — تطبیق هوشمند پرس‌وجو همراه با تشخیص خودکار حوزه‌ی درخواست

## 📦 نصب و راه‌اندازی

### پیش‌نیازها

- پایتون ۳.x (بدون نیاز به هیچ وابستگی خارجی)
- برای دسترسی از خط فرمان: پوشه‌ی `scripts` را به `PATH` اضافه کنید

### راه‌اندازی دستی

این مخزن را کلون کنید:

```bash
git clone https://github.com/bazidasi/persian-font-ui-skill.git
cd persian-font-ui-skill
```

### برای Claude Code

مهارت در مسیر `.claude/skills/persian-font-use-skill/` قرار دارد و همراه همین مخزن منتشر می‌شود. Claude هنگام کار روی وظایف تایپوگرافی فارسی، به‌صورت خودکار از آن استفاده می‌کند.

```bash
# جست‌وجو در پایگاه داده‌ی فونت‌ها
python3 .claude/skills/persian-font-use-skill/scripts/search.py "Vazirmatn"

# پیشنهاد فونت برای یک کاربرد مشخص
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --font-recommendation --use-case "dashboard" --style "modern"

# تولید کد CSS یکپارچه‌سازی
python3 .claude/skills/persian-font-use-skill/scripts/search.py "" --generate-css --font "Vazirmatn" --method "google-fonts"
```

برای مشاهده‌ی گردش‌کار کامل عامل، [`CLAUDE.md`](CLAUDE.md) و [`SKILL.md`](.claude/skills/persian-font-use-skill/SKILL.md) را ببینید.

### نمونه‌ی جاوااسکریپت

```javascript
const { PersianFontSkill } = require('./src/persian-font-skill');

const fontSkill = new PersianFontSkill();

// دریافت یک پیشنهاد هوشمند
const recommendation = fontSkill.recommend({ useCase: 'web-ui', license: 'open-source' });
// خروجی: { primary: { name: 'Vazirmatn', ... }, alternatives: [...], reasoning: '...' }

// دریافت کد یکپارچه‌سازی CSS
const cssSnippet = fontSkill.generateCSS('Vazirmatn', {
  method: 'google-fonts',
  weights: [400, 700]
});
```

### نمونه‌ی پایتون

```python
from persian_font_skill import PersianFontSkill

font_skill = PersianFontSkill()

recommendation = font_skill.recommend(
    use_case='body-reading',
    license_type='free',
    style='serif'
)

print(recommendation)
# هر دو سبک فراخوانی کار می‌کنند:
# font_skill.recommend({'useCase': 'body-reading', 'license': 'open-source'})
```

## 🧠 قابلیت‌های اصلی

### ۱. موتور هوشمند پیشنهاد فونت

نیازمندی‌های پروژه را تحلیل می‌کند و بهترین گزینه‌های فونت را برمی‌گرداند:

```javascript
const config = {
  useCase: 'headlines',        // web-ui (رابط کاربری) | body-reading (متن خواندنی) | headlines (تیتر) | calligraphy (خوشنویسی) | legacy (میراثی)
  license: 'commercial',       // open-source (متن‌باز) | commercial (تجاری) | any (هرکدام)
  style: 'sans-serif',         // sans-serif | serif | display | nastaliq
  weights: ['medium', 'bold'],
  variableFont: false,
  farsiDigits: true,
  bilingual: true
};

const result = fontSkill.recommend(config);
```

### ۲. پایگاه داده‌ی فونت‌ها

به اطلاعات کامل ۲۵ فونت فارسی دسترسی داشته باشید:

```javascript
const fontInfo = fontSkill.getFontDetails('Vazirmatn');
/*
خروجی:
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

### ۳. تولید کد CSS

به‌صورت خودکار CSSِ آماده‌ی استفاده در محیط تولید (production-ready) می‌سازد:

```javascript
// CDN گوگل فونتس
fontSkill.generateCSS('Vazirmatn', { method: 'google-fonts' });

// CDN جی‌دلیور
fontSkill.generateCSS('Sahel', { method: 'jsdelivr' });

// @font-face سفارشی
fontSkill.generateCSS('IRANSans', {
  method: 'self-hosted',
  path: '/fonts/iransans/'
});
```

### ۴. بررسی‌گر مجوز

مجوز فونت را برای پروژه‌ی خود راستی‌آزمایی کنید:

```javascript
const licenseInfo = fontSkill.checkLicense('IRANSans', {
  commercialUse: true,
  modification: false,
  distribution: true
});

// خروجی: { allowed: false, reason: 'Requires commercial license from Fontiran' }
```

### ۵. مشاور کارایی

توصیه‌های بهینه‌سازی دریافت کنید:

```javascript
const perfAdvice = fontSkill.getPerformanceTips('Vazirmatn', {
  target: 'web',
  audience: 'iran',
  connection: 'slow'
});
```

## 📊 دسته‌بندی فونت‌ها

### سانس‌سریف (رابط کاربری مدرن)
- **وزیرمتن (Vazirmatn)** — استاندارد بالفعل، ۹ وزن + نسخه‌ی متغیر
- **ساحل (Sahel)** — صمیمی، دارای نسخه‌های با ارقام فارسی
- **استعداد (Estedad)** — ستاره‌ی نوظهور، بهینه برای نمایشگر
- **ایران‌سنس (IRANSans)** — معیار تجاری در ایران
- **پرستو (Parastoo)** — فارسیِ مدرن و ظریف

### نسخ / سریف (خواندنی)
- **امیری (Amiri)** — نسخِ کلاسیک، ایده‌آل برای کتاب
- **نوتو نسخ عربی (Noto Naskh Arabic)** — پیش‌فرض اندروید، بسیار خوانا
- **مرکزی (Markazi Text)** — فشرده و شفاف، مناسب مجله
- **تحریر (Tahrir)** — بافت خاکستری بهینه برای روزنامه

### نمایشی / تیترها
- **لاله‌زار (Lalezar)** — سبک پوسترهای وینتیج فارسی
- **نوتو کوفی عربی (Noto Kufi Arabic)** — هندسی و مدرن
- **بالو بهاجان ۲ (Baloo Bhaijaan 2)** — شاد و گرد

### خوشنویسی (نستعلیق)
- **ایران‌نستعلیق (IranNastaliq)** — خط سنتی آبشاری
- **گلزار (Gulzar)** — نستعلیقِ معاصر با پشتیبانی لاتین

### کلاسیک‌های میراثی
- **نازنین، لوتوس، تیتر، یکان (Nazanin, Lotus, Titr, Yekan)** — استانداردهای نهادی

## 🎨 ماتریس کاربردها

| کاربرد | فونت اصلی | جایگزین‌ها | مجوز |
|--------|-----------|------------|------|
| رابط کاربری وب مدرن | Vazirmatn | Sahel, Estedad | OFL |
| داشبورد | Vazirmatn | IRANSans, Sahel-FD | OFL/تجاری |
| مطالعه‌ی متن بلند | Amiri | Noto Naskh, Markazi | OFL |
| تیتر/پوستر | Lalezar | Noto Kufi, Titr | OFL/میراثی |
| شعر/خوشنویسی | IranNastaliq | Gulzar | آزاد |
| سازمانی (ایران) | IRANSans | Vazirmatn | تجاری/OFL |
| رابط کاربری دوزبانه | Vazirmatn | Estedad, Noto Sans | OFL |

## 🔧 مرجع API

### کلاس `PersianFontSkill`

#### متدها

##### `recommend(options: RecommendationOptions): FontRecommendation`

پیشنهادهای هوشمند فونت دریافت کنید.

**پارامترها:**
- `useCase`: `'web-ui' | 'body-reading' | 'headlines' | 'calligraphy' | 'legacy' | 'bilingual'`
- `license`: `'open-source' | 'commercial' | 'any'`
- `style`: `'sans-serif' | 'serif' | 'display' | 'nastaliq' | 'any'`
- `weights`: `string[]` — وزن‌های موردنیاز فونت
- `variableFont`: `boolean` — ترجیح فونت متغیر
- `farsiDigits`: `boolean` — نیاز به ارقام فارسی
- `bilingual`: `boolean` — نیاز به پشتیبانی از خط لاتین

**مقدار بازگشتی:** شیء `FontRecommendation` شامل فونت اصلی، جایگزین‌ها و دلیل انتخاب.

---

##### `getFontDetails(fontName: string): FontDetails`

اطلاعات جامع یک فونت را بازیابی کنید.

**پارامترها:**
- `fontName`: نام فونت (مثلاً `'Vazirmatn'` یا `'Amiri'`)

**مقدار بازگشتی:** فراداده‌ی کامل فونت شامل وزن‌ها، منابع و مجوز.

---

##### `generateCSS(fontName: string, options?: CSSOptions): string`

تولید کد یکپارچه‌سازی CSS.

**پارامترها:**
- `fontName`: نام فونت هدف
- `options.method`: `'google-fonts' | 'jsdelivr' | 'self-hosted' | 'fontsource'`
- `options.weights`: `Number[]` — وزن‌هایی که باید در CSS گنجانده شوند
- `options.display`: `'swap' | 'block' | 'fallback' | 'optional'`
- `options.path`: `string` — برای میزبانی محلی (مسیر داخلی)

**مقدار بازگشتی:** رشته‌ی CSS آماده‌ی درج در پروژه.

---

##### `checkLicense(fontName: string, usage: LicenseUsage): LicenseResult`

انطباق مجوز را بررسی کنید.

**پارامترها:**
- `fontName`: فونت موردبررسی
- `usage.commercialUse`: `boolean`
- `usage.modification`: `boolean`
- `usage.distribution`: `boolean`
- `usage.attribution`: `boolean`

**مقدار بازگشتی:** نتیجه‌ی انطباق مجوز به‌همراه اقدامات مجاز و محدودیت‌ها.

---

##### `getAllFonts(): FontDetails[]`

کل پایگاه داده‌ی فونت‌ها را بازیابی کنید.

**مقدار بازگشتی:** آرایه‌ای از تمام ۲۵ ورودی فونت.

---

##### `getFontsByCategory(category: string): FontDetails[]`

فونت‌ها را بر اساس دسته فیلتر کنید.

**دسته‌ها:** `'sans-serif'`، `'serif'`، `'display'`، `'nastaliq'`، `'legacy'`

---

##### `compareFonts(fontNames: string[]): ComparisonResult`

مقایسه‌ی کنارِ‌هم چند فونت.

---

##### `getPerformanceTips(fontName: string, context: PerformanceContext): PerformanceAdvice`

توصیه‌های بهینه‌سازی برای استقرار وب.

## 📝 نمونه‌ها

### راه‌اندازی کامل یک پروژه‌ی وب

```javascript
import { PersianFontSkill } from 'persian-font-use-skill';

const fontSkill = new PersianFontSkill();

// تحلیل نیازمندی‌های پروژه
const projectConfig = {
  type: 'ecommerce',
  audience: 'iran',
  needs: ['ui', 'product-descriptions', 'headlines'],
  budget: 'zero', // فقط متن‌باز
  performance: 'critical'
};

// دریافت پیشنهاد جامع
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

// تولید CSS کامل
const css = `
/* فونت رابط کاربری */
${fontSkill.generateCSS(fonts.ui.primary.name, { method: 'google-fonts' })}

/* فونت متن بدنه */
${fontSkill.generateCSS(fonts.body.primary.name, { method: 'google-fonts' })}

/* فونت تیترها */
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

### بررسی انطباق مجوز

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

  console.log(`${font} برای ${use}:`,
    result.allowed ? '✅ مجاز' : '❌ محدودشده',
    result.reason
  );
});
```

### جفت‌سازی فونت دوزبانه

```javascript
const pairings = fontSkill.getBilingualPairings({
  persianStyle: 'modern',
  latinStyle: 'geometric',
  useCase: 'tech-startup'
});

/*
جفت‌های پیشنهادی مانند:
- وزیرمتن (فارسی) + Roboto (لاتین)
- استعداد (فارسی) + Inter (لاتین)
- ساحل (فارسی) + Open Sans (لاتین)
*/
```

## 🌐 یکپارچه‌سازی با CDN

### گوگل فونتس (توصیه‌شده برای اغلب فونت‌ها)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@100..900&display=swap" rel="stylesheet">
```

### جی‌دلیور (برای فونت‌های میزبانی‌شده در گیت‌هاب)

```html
<link href="https://cdn.jsdelivr.net/npm/sahel-font@latest/dist/Sahel.woff2" rel="preload" as="font" type="font/woff2" crossorigin>
```

### فونت‌سورس (مبتنی بر NPM)

```bash
npm install @fontsource/vazirmatn
```

```javascript
import '@fontsource/vazirmatn/400.css';
import '@fontsource/vazirmatn/700.css';
```

## 🎯 درخت تصمیم‌گیری

```
شروع
  │
  ├─ خوشنویسی/شعر لازم دارید؟ → ایران‌نستعلیق یا گلزار
  │
  ├─ تیتر/نمایشی لازم دارید؟
  │   ├─ سبک پوستر وینتیج → لاله‌زار
  │   ├─ هندسی و مدرن → نوتو کوفی عربی
  │   └─ سنتیِ پررنگ → تیتر (میراثی)
  │
  ├─ متن بدنه/خواندنی لازم دارید؟
  │   ├─ کلاسیک/ادبی → امیری
  │   ├─ کتاب مدرن → مرکزی
  │   └─ خواندن روی نمایشگر → نوتو نسخ عربی
  │
  └─ رابط کاربری/کاربرد عمومی لازم دارید؟
      ├─ پروژه‌ی تجاری در ایران → ایران‌سنس (پولی)
      ├─ متن‌باز ترجیح دارد → وزیرمتن (پیش‌فرض)
      ├─ ارقام فارسی لازم دارید → ساحل-FD
      ├─ تمرکز دوزبانه → استعداد
      └─ صمیمی/خودمانی → ساحل
```

## 📋 خلاصه‌ی مجوزهای فونت

| نوع مجوز | فونت‌ها | استفاده‌ی تجاری | ویرایش | ارجاع‌گذاری |
|----------|---------|------------------|--------|-------------|
| **SIL OFL** | وزیرمتن، ساحل، امیری، لاله‌زار، پرستو، خانواده‌ی نوتو | ✅ بله | ✅ بله | توصیه می‌شود |
| **تجاری** | ایران‌سنس، ایران‌سنس‌ایکس | ⚠️ نیازمند لایسنس پولی | ❌ خیر | الزامی |
| **شخصی رایگان** | بی نازنین، بی لوتوس، بی تیتر، بی یکان | ⚠️ بررسی شود | ❌ خیر | الزامی |
| **انتشار آزاد** | ایران‌نستعلیق | ✅ بله | ❌ خیر | الزامی |

## 🛠 توسعه

### ساخت از سورس

```bash
# کلون مخزن
git clone https://github.com/bazidasi/persian-font-ui-skill.git
cd persian-font-ui-skill

# نصب وابستگی‌ها
npm install

# اجرای تست‌ها
npm test

# ساخت بسته
npm run build
```

### اجرای تست‌ها

```bash
npm test
# یا
pytest tests/
```

## 🤝 مشارکت

از مشارکت شما استقبال می‌کنیم! لطفاً این دستورالعمل‌ها را دنبال کنید:

1. مخزن را فورک کنید
2. یک شاخه‌ی ویژگی بسازید (`git checkout -b feature/amazing-feature`)
3. تغییرات خود را کامیت کنید (`git commit -m 'Add amazing feature'`)
4. شاخه را پوش کنید (`git push origin feature/amazing-feature`)
5. یک پول‌ریکوئست باز کنید

### حوزه‌های پیشنهادی برای مشارکت

- افزودن فونت‌های بیشتر به پایگاه داده
- بهبود الگوریتم‌های پیشنهاد
- افزودن پشتیبانی از چارچوب‌های عامل هوشمند بیشتر
- ترجمه‌ی مستندات به فارسی (✅ انجام شد — [`README.fa.md`](README.fa.md) را ببینید)
- افزودن کامپوننت‌های پیش‌نمایش بصری فونت
- ابزارهای بنچمارک کارایی

## 📄 مجوز

این بسته‌ی مهارت تحت **مجوز MIT** منتشر شده است.

توجه: هر فونت مجوز مخصوص خود را دارد (بیشتر SIL OFL). پیش از هرگونه استفاده‌ی تجاری، حتماً مجوز اختصاصی همان فونت را بررسی کنید.

## 🙏 قدردانی

- **صابر راستیکردار** — خالق وزیرمتن، ساحل و بسیاری از فونت‌های متن‌باز بنیادین فارسی
- **تیم گوگل فونتس** — برای میزبانی و نگهداری فونت‌های فارسی متعدد
- **فونتیران** — برای تایپوگرافی حرفه‌ای فارسی (خانواده‌ی ایران‌سنس)
- **برنا رایانه** — فونت‌های کلاسیک میراثی فارسی
- **خالد حسنی** — خالق فونت امیری

## 📚 منابع

- [وزیرمتن در گیت‌هاب](https://github.com/rastikerdar/vazirmatn)
- [گوگل فونتس — عربی/فارسی](https://fonts.google.com/?subset=arabic)
- [فونت‌سورس — فونت‌های فارسی](https://fontsource.org/fonts?category=arabic)
- [مجموعه‌ی فونت‌های راستیکردار](https://github.com/rastikerdar)
- [فونتیران (تجاری)](https://fontiran.com)

## 📬 تماس و پشتیبانی

- **گیت‌هاب ایشوز**: [گزارش باگ یا درخواست قابلیت](https://github.com/bazidasi/persian-font-ui-skill/issues)
- **دیسکاشن‌ها**: [پرسش و پاسخ جامعه](https://github.com/bazidasi/persian-font-ui-skill/discussions)

---

**با ❤️ برای جامعه‌ی فارسی‌زبان و فراتر از آن**

*نسخه‌ی ۱.۱.۰*

</div>

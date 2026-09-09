/**
 * Persian Font Use Skill - JavaScript example
 *
 * Run: node examples/example.js
 */
const { PersianFontSkill } = require('../src/persian-font-skill');

const fontSkill = new PersianFontSkill();

// 1. Recommend fonts for a web UI (open-source only)
const ui = fontSkill.recommend({ useCase: 'web-ui', license: 'open-source', variableFont: true });
console.log('UI font:      ', ui.primary.name, '-', ui.reasoning);

// 2. Recommend a reading font
const body = fontSkill.recommend({ useCase: 'body-reading', license: 'open-source' });
console.log('Reading font: ', body.primary.name);

// 3. Recommend a headline font
const display = fontSkill.recommend({ useCase: 'headlines' });
console.log('Display font: ', display.primary.name);

// 4. Generate CSS for each (Google Fonts CDN)
console.log('\n' + fontSkill.generateCSS(ui.primary.name, { method: 'google-fonts' }));

// 5. Verify licenses before shipping
const check = fontSkill.checkLicense('IRANSans', { commercialUse: true });
console.log('IRANSans commercial use allowed?', check.allowed, '-', check.reason);

/**
 * Persian Font Use Skill - Test Suite
 */

const { PersianFontSkill, FONT_DATABASE } = require('../src/persian-font-skill');

// Initialize skill
const fontSkill = new PersianFontSkill();

let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    console.log(`✅ ${name}`);
    passed++;
  } catch (error) {
    console.error(`❌ ${name}`);
    console.error(`   Error: ${error.message}`);
    failed++;
  }
}

function assertEqual(actual, expected, message) {
  if (actual !== expected) {
    throw new Error(`${message}: expected ${expected}, got ${actual}`);
  }
}

function assertTrue(condition, message) {
  if (!condition) {
    throw new Error(message);
  }
}

console.log('Running Persian Font Use Skill Tests...\n');

// Test 1: Font database loaded
test('Font database should be loaded', () => {
  assertTrue(FONT_DATABASE.length > 0, 'Font database should not be empty');
  assertEqual(FONT_DATABASE.length, 25, 'Should have 25 fonts');
});

// Test 2: Get font details
test('getFontDetails should return font information', () => {
  const vazirmatn = fontSkill.getFontDetails('Vazirmatn');
  assertTrue(vazirmatn !== null, 'Should find Vazirmatn');
  assertEqual(vazirmatn.name, 'Vazirmatn', 'Font name should match');
  assertEqual(vazirmatn.category, 'sans-serif', 'Category should be sans-serif');
});

// Test 3: Recommend fonts for web-ui
test('recommend should return web-ui recommendations', () => {
  const rec = fontSkill.recommend({ useCase: 'web-ui', license: 'open-source' });
  assertTrue(rec.primary !== null, 'Should have primary recommendation');
  assertTrue(rec.alternatives.length > 0, 'Should have alternatives');
  assertEqual(rec.primary.name, 'Vazirmatn', 'Primary should be Vazirmatn for web-ui');
});

// Test 4: Recommend fonts for body-reading
test('recommend should return body-reading recommendations', () => {
  const rec = fontSkill.recommend({ useCase: 'body-reading', style: 'serif' });
  assertTrue(rec.primary !== null, 'Should have primary recommendation');
  assertTrue(['Amiri', 'Noto Naskh Arabic', 'Markazi Text'].includes(rec.primary.name), 
    'Should recommend serif font for reading');
});

// Test 5: Recommend fonts for headlines
test('recommend should return headline recommendations', () => {
  const rec = fontSkill.recommend({ useCase: 'headlines' });
  assertTrue(rec.primary !== null, 'Should have primary recommendation');
  assertTrue(['Lalezar', 'Noto Kufi Arabic'].includes(rec.primary.name), 
    'Should recommend display font for headlines');
});

// Test 6: Generate Google Fonts CSS
test('generateCSS should generate Google Fonts CSS', () => {
  const css = fontSkill.generateCSS('Vazirmatn', { method: 'google-fonts', weights: [400, 700] });
  assertTrue(css.includes('@import'), 'Should contain @import');
  assertTrue(css.includes('fonts.googleapis.com'), 'Should reference Google Fonts');
});

// Test 7: Generate self-hosted CSS
test('generateCSS should generate self-hosted CSS', () => {
  const css = fontSkill.generateCSS('Vazirmatn', { 
    method: 'self-hosted', 
    weights: [400],
    path: '/fonts/'
  });
  assertTrue(css.includes('@font-face'), 'Should contain @font-face');
  assertTrue(css.includes('/fonts/'), 'Should include custom path');
});

// Test 8: Check OFL license
test('checkLicense should allow commercial use for OFL fonts', () => {
  const result = fontSkill.checkLicense('Vazirmatn', { commercialUse: true });
  assertTrue(result.allowed, 'OFL fonts should allow commercial use');
  assertEqual(result.license, 'SIL OFL', 'License should be SIL OFL');
});

// Test 9: Check commercial license restriction
test('checkLicense should restrict commercial use for IRANSans', () => {
  const result = fontSkill.checkLicense('IRANSans', { commercialUse: true });
  assertTrue(!result.allowed, 'IRANSans should require paid license');
  assertTrue(result.reason.includes('commercial'), 'Should mention commercial license');
});

// Test 10: Get all fonts
test('getAllFonts should return all fonts', () => {
  const fonts = fontSkill.getAllFonts();
  assertEqual(fonts.length, 25, 'Should return 25 fonts');
  assertTrue(fonts.every(f => f.name && f.category), 'All fonts should have name and category');
});

// Test 11: Get fonts by category
test('getFontsByCategory should filter fonts', () => {
  const sansSerif = fontSkill.getFontsByCategory('sans-serif');
  assertTrue(sansSerif.length > 0, 'Should find sans-serif fonts');
  // Note: returned objects don't include category field, so we check count instead
  assertEqual(sansSerif.length, 12, 'Should have 12 sans-serif fonts');
  
  const nastaliq = fontSkill.getFontsByCategory('nastaliq');
  assertTrue(nastaliq.length > 0, 'Should find nastaliq fonts');
});

// Test 12: Compare fonts
test('compareFonts should compare multiple fonts', () => {
  const comparison = fontSkill.compareFonts(['Vazirmatn', 'Amiri', 'Lalezar']);
  assertTrue(comparison.fonts.length === 3, 'Should compare 3 fonts');
  assertTrue(comparison.recommendation.includes('popularity'), 'Should have popularity recommendation');
});

// Test 13: Performance tips
test('getPerformanceTips should return optimization advice', () => {
  const tips = fontSkill.getPerformanceTips('Vazirmatn', { audience: 'iran', connection: 'slow' });
  assertTrue(tips.tips.length > 0, 'Should have tips');
  assertTrue(tips.loadStrategy.strategy === 'critical-first', 'Should recommend critical-first for slow connections');
});

// Test 14: Bilingual pairings
test('getBilingualPairings should return font pairings', () => {
  const pairings = fontSkill.getBilingualPairings();
  assertTrue(pairings.length > 0, 'Should have pairings');
  assertTrue(pairings[0].persian && pairings[0].latin, 'Should have persian and latin fonts');
});

// Test 15: Variable font detection
test('Variable fonts should be correctly identified', () => {
  const vazirmatn = fontSkill.getFontDetails('Vazirmatn');
  assertTrue(vazirmatn.variableFont, 'Vazirmatn should support variable fonts');
  
  const rec = fontSkill.recommend({ useCase: 'web-ui', variableFont: true });
  assertTrue(rec.primary.variableFont, 'Should prioritize variable fonts when requested');
});

// Test 16: Farsi digits filter
test('farsiDigits filter should work', () => {
  const rec = fontSkill.recommend({ farsiDigits: true });
  if (rec.primary) {
    assertTrue(rec.primary.farsiDigits || rec.alternatives.some(a => a.name === 'Sahel'), 
      'Should include Sahel which has Farsi digits variant');
  }
});

// Test 17: Case insensitive search
test('Font search should be case insensitive', () => {
  const vazirmatn1 = fontSkill.getFontDetails('Vazirmatn');
  const vazirmatn2 = fontSkill.getFontDetails('vazirmatn');
  const vazirmatn3 = fontSkill.getFontDetails('VAZIRMATN');
  
  assertTrue(vazirmatn1 !== null, 'Should find with proper case');
  assertTrue(vazirmatn2 !== null, 'Should find with lowercase');
  assertTrue(vazirmatn3 !== null, 'Should find with uppercase');
});

// Test 18: Handle unknown font
test('Should handle unknown fonts gracefully', () => {
  const unknown = fontSkill.getFontDetails('UnknownFont123');
  assertEqual(unknown, null, 'Should return null for unknown font');
  
  const css = fontSkill.generateCSS('UnknownFont123');
  assertTrue(css.includes('not found'), 'Should indicate font not found in CSS');
});

// Print results
console.log('\n' + '='.repeat(50));
console.log(`Tests completed: ${passed + failed}`);
console.log(`✅ Passed: ${passed}`);
console.log(`❌ Failed: ${failed}`);
console.log('='.repeat(50));

process.exit(failed > 0 ? 1 : 0);

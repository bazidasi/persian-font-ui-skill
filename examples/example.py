"""Persian Font Use Skill - Python example

Run: python3 examples/example.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from persian_font_skill import PersianFontSkill

font_skill = PersianFontSkill()

# 1. Documented kwargs calling style
recommendation = font_skill.recommend(
    use_case='body-reading',
    license_type='free',   # 'free' is an alias for 'open-source'
    style='serif'
)
print('Reading font: ', recommendation['primary']['name'])
print('Reasoning:    ', recommendation['reasoning'])

# 2. Dict calling style (also supported)
ui = font_skill.recommend({'useCase': 'web-ui', 'license': 'open-source'})
print('UI font:      ', ui['primary']['name'])

# 3. Generate CSS
css = font_skill.generate_css('Vazirmatn', method='google-fonts', weights=[400, 700])
print('\n' + css)

# 4. License compliance
result = font_skill.check_license('Vazirmatn', commercial_use=True)
print('\nVazirmatn commercial use allowed?', result['allowed'], '-', result['license'])

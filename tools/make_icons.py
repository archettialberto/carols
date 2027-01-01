"""Redraw the PNG app icons from web/icons/icon.svg (Playwright + Chromium and a colour emoji font)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ICONS = Path(__file__).resolve().parents[1]/'web'/'icons'
svg = (ICONS/'icon.svg').read_text(encoding='utf-8')
square = svg.replace(' rx="112"', '')  # phones round these themselves
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
    for name, size, drawing in (('icon-192', 192, svg), ('icon-512', 512, svg), ('icon-maskable-512', 512, square), ('apple-touch-icon', 180, square)):
        page = browser.new_page(viewport={'width': size, 'height': size})
        page.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{size}px;height:{size}px}}</style>{drawing}')
        page.screenshot(path=str(ICONS/f'{name}.png'), omit_background=True)
        print(name)
    browser.close()

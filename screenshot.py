from playwright.sync_api import sync_playwright

out = 'results_page.png'
url = 'http://localhost:3000'

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 900})
    page.goto(url, wait_until='networkidle')
    page.screenshot(path=out, full_page=True)
    browser.close()

print(out)
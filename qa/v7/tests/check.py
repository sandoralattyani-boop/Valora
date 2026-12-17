from playwright.sync_api import sync_playwright
pw=sync_playwright().start()
browser=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM','/tmp/chromium'),args=['--no-sandbox'])
url='http://127.0.0.1:8765'

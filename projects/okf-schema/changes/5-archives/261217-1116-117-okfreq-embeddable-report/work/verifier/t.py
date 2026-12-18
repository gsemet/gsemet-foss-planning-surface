from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r"C:\Users\gaeta\AppData\Local\ms-playwright\chromium-1259\chrome-win64\chrome.exe")
    pg=b.new_page(); pg.set_content("<h1>x</h1>"); print(pg.evaluate("getComputedStyle(document.querySelector('h1')).fontSize"), b.version); b.close()

from playwright.sync_api import sync_playwright # type: ignore

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://www.google.com/')
    print(page.title())
    browser.close()
    

# import playwright ---> start playwright  ---> launch browser--->open tab---> 
# ---> open tab ---> visit website ---> get title ---> close browser 

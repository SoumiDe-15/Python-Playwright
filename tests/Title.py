#Python playwright script that launches Google chrome and prints the title

from playwright.sync_api import sync_playwright # type: ignore

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
#navigate to website
    page.goto("https://www.google.com")
    
#print the page title
    print("page title: ", page.title())
    
    browser.close()
    
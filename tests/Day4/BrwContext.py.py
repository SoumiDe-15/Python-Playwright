import time
import re
import pytest
from playwright.sync_api import Page, Playwright, expect    #type: ignore

#Browser ---> Context ---> Page/s
def test_simpleAlert(playwright:Playwright):   #playwright fixture is used
    #create browser
    # chromium = playwright.chromium
    # browser = playwright.chromium.launch()
    
    browser=playwright.chromium.launch(headless=False)    #create browser
    context1=browser.new_context()       #create context

    page1=context1.new_page()       #created another page
    page2=context1.new_page()   #created 1 page

    page1.goto("https://playwright.dev/python/")
    page1.wait_for_timeout(3000)
    expect(page1).to_have_title("Fast and reliable end-to-end testing for modern web apps | Playwright Python")

    #using another URL/different application
    page2.goto("https://www.selenium.dev/documentation/webdriver/getting_started/")
    page2.wait_for_timeout(3000)
    expect(page2).to_have_title("Getting started | Selenium")



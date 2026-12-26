import re

import pytest
from playwright.sync_api import expect  # type: ignore  #we are following synchronise type
from playwright.async_api import async_playwright  # type: ignore
from playwright.sync_api import Page   # type:ignore

def test_google_search(page):  #here page is a fixture
    page.wait_for_timeout(3000)  #wait fpor 3sec to ensure google to navigate 
    page.goto("https://www.google.com/")
    try:
        page.get_by_role("button", name="Accept all").click(timeout=5000)
    except:
        print("No popup to accept")
    page.get_by_role("combobox", name="search").fill("Playwright Python")
    page.keyboard.press("Enter")
    expect(page).to_have_title(re.compile("Playwright Python"))


def test_verifyPageURL(page):
    myURL = page.url()
    page.goto("same URL")   #os a buiilt in fixture . Passing URL
    expect(page).to_have_url("Same URL ") #expected URL


#############################################################################
@pytest.mark.asyncio
async def test_verifyTitle():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        mypage = await browser.new_page()
        await mypage.goto("Same URL")
        expect(mypage).to_have_title("ame URL ")
        myTitle = await mypage.title()
        print("title of the page", myTitle)
        await browser.close()
    
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def test_verification(page:Page):
    page.goto("https://playwright.dev/python/docs/intro")
    #for assertion use expect 
    expect(page).to_have_url("https://playwright.dev/python/docs/intro")        #expect URL

def test_verifyTitle(page:Page):
    page.goto("https://playwright.dev/python/docs/intro")
    mytitle= page.title()
    print("title of the page", mytitle)
    
import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def test_verify_CSS_Selector(page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    
    #tag id
    page.locator("input#small-searchterms").fill("T-shirts")     #format for css locator: tag#id
    page.locator("#small-searchterms").fill("T-shirts")
    page.wait_for_timeout(5000)

    #tag class -  this may locate multiple elements
    page.locator("input.search-box-text").fill("T-shirts")
    page.locator(".search-box-text").fill("T-shirts")
    page.wait_for_timeout(5000)

    #tag-attribute
    page.locator("input[name=q]").fill("T-shirts")
    page.locator("[name=q]").fill("T-shirts")
    page.wait_for_timeout(5000)

    #tag class attribute  for unique
    page.locator("input.search-box-text[name=q]").fill("T-shirts")
    page.locator("input.search-box-text[value='Search store']").fill("T-shirts")
    page.wait_for_timeout(5000) 
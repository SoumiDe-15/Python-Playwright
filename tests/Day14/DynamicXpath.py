import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def test_verify_DynamicXpath(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    for i in range(5):   #click for 5 times 
        button=page.locator("//button[text()='STOP' or text()='START']")
        button.click()
        page.wait_for_timeout(2000)
        
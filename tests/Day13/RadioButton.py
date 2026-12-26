import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def verify_input_box(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    maleRadio=page.locator("#male")

    #assertion
    expect(maleRadio).to_be_visible()
    expect(maleRadio).to_be_enabled()
    expect(maleRadio).not_to_be_checked()   #should not be check

    #action of an element
    #select radio button
    maleRadio.check()

    page.wait_for_timeout(5000)
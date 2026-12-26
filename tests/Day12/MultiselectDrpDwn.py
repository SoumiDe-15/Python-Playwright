import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def test_multi_select_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #css selector
    #colors = page.locator("select#colors option")

    #select multiple options from the drop down -3 ways
    #page.locator("#colors").select_option(["Red","Blue","Green"])  #by label
    colors=page.locator("#colors")
    colors.select_option(label=["Red","Blue","Green"])

    #select by values
    page.locator("#colors").select_option(value=["red","white","green"])

    #select using index
    page.locator("#color").select_option(index=[4,2])

    #get all available colors
    all_colors = colors.all_text_contents()
    print(all_colors)
    # output: ['Red', 'Blue', 'Green', 'Yellow', 'Red', 'White', 'Green']
    
    dropdown_option = page.locator("#colors>option")
    expect(dropdown_option).to_have_count(7)
    page.wait_for_timeout(5000)
import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def verify_SingleSelect_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #3 ways to select options from the dropdown
    #these countres are case sensitive
    page.locator("#country").select_option("India")    #by label
    page.locator("#country").select_option(label="India")   #by label
    
    #Using value
    page.locator("#country").select_option("germany")   #by value    
    page.locator("#country").select_option(value="India")     #by value
    
    #using index
    page.locator("country").select_option(index=3)  #by index. index starts from 02 
    
    #check number of options in the dropdown. it is CSS
    dropDownOptions = page.locator("#country>option")
    expect(dropDownOptions).to_have_count(10)

    #all text content stored in variable option_text
    option_text = [text.strip() for text in dropDownOptions.all_text_contents()]    #all text content will return the list collections
    print(option_text)

    #print countries using loop
    for option in option_text :
        print(option)
    page.wait_for_timeout(5000)
    
    #visibility assertion is not possible
    #in python there is no assertion for option selected
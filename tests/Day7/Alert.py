
#there are 3 kinds of alert
#Simple Laert, Prompt alert, Confirmation alert

import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

@pytest.mark.skip
def test_simpleAlert(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")    

#Approach1:
#registration of an event
    def handle_dialog(dialog):
        dialog.accept()
    page.on("dialog", handle_dialog)

    page.get_by_role("button", name="Simple Alert").click()
    page.wait_for_timeout(3000)


def test_simple_dialog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    
#approach2
    page.on("dialog", lambda dialog: dialog.accept())
    page.wait_for_timeout(3000)

    page.get_by_role("button", name="Simple Alert").click()
    page.wait_for_timeout(5000)

@pytest.marks.skip
def test_confirmation_dialog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    
    page.on("dialog", lambda dialog: dialog.dismiss())
    page.wait_for_timeout(3000)
    
    confirmatoinButton=page.get_by_role("button", name="Confirmation Alert")
    confirmatoinButton.click()

    Valid_text=page.get_by_text("You pressed Cancel!", exact=True).inner_text()
    print("text for validayytion",  Valid_text)
    expect(page.locator("#demo")).to_have_text("You pressed Cancel!")
    page.wait_for_timeout(3000)


def test_prompt_dialog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
        
    page.on("dialog", lambda dialog: dialog.accept('John'))
    page.wait_for_timeout(3000)
    
    PromptButton=page.get_by_role("button", name="Prompt Alert")
    PromptButton.click()

    Valid_text=page.get_by_text("You pressed Cancel!", exact=True).inner_text()
    print("text for validayytion",  Valid_text)
    expect(page.locator("#demo")).to_have_text("Hello Harry Potter246! How are you today?")
    page.wait_for_timeout(5000)

import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def verify_input_box(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    textBox=page.locator("#name").fill("soumi de")

#visibility and enable or not
    expect(textBox).to_be_visible()
    expect(textBox).to_be_enabled()

#check the attribute of the element
    expect(textBox).to_have_attribute("maxlength","15")

#get an attribute of the element
    maxlength=(textBox).get_attribute("maxlength")
    assert maxlength=="15"

#fill the text box
    textBox.fill("John Kennedy")
    entered_value =textBox.input_value()
    print(" value entered is" , entered_value)
    page.wait_for_timeout(5000)
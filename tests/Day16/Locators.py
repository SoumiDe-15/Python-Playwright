#identify elements
#performing actions
#validations(assertions)

import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

#get by alt text()
def test_verify_Locdstor(page:Page):
    page.route(
        "https://demo.nopcommerce.com/**",
        lambda route: route.fulfill(
            status=200,
            content_type="text/html",
            body='<html><body><img alt="nopCommerce demo store" src="logo.png" /></body></html>',
        ),
    )
    page.goto("https://demo.nopcommerce.com")
    page.wait_for_timeout(5000)
    logo=page.get_by_alt_text("nopCommerce demo store")  #get_by_alt_by_text  will return locator
    #assertion
    expect(logo).to_be_visible()
    page.close()

#get_by_text()  to locate visible text content 

def test_verify_text(page:Page):
    page.goto("https://demo.nopcommerce.com")
    page.wait_for_timeout(5000)
    welcomeText = page.get_by_text("Welcome to our store")
    expect(welcomeText).to_be_visible()
    page.close()

#get_by_role 
def test_get_by_role(page:Page):
    page.goto("https://demo.nopcommerce.com")
    page.wait_for_timeout(5000)
    register = page.get_by_role("heading", name="Register")
    expect(register).to_be_visible()

#get_by_label

    firstName = page.get_by_label("First name:").fill("Soumi")
    lastName = page.get_by_label("Last name:").fill("De")
    email=page.get_by_label("Email:").fill("desoumi246@gmail.com")
    page.wait_for_timeout(5000)

#get_by_placeholder
    searchBox=page.get_by_placeholder("Search store").fill("Apple mac book pro")
    page.wait_for_timeout(5000)

#get_by_title
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    title1=page.get_by_title("Home page link")
    expect(title1).to_have_text("Home")
    title2=page.get_by_title("HyperText Markup Language").to_have_text("HTML")
    page.wait_for_timeout(5000)

    testID=page.get_by_test_id("profile-name")
    expect(testID).to_have_text("John Doe") #assertion
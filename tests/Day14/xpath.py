import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def test_xpath_locators(page:Page):
    #launch URL
    page.goto("https://demowebshop.tricentis.com/")

    #absolute xpath (full xpath)
    logo=page.locator("/html[1]/body[1]/div[4]/div[1]/div[1]/div[1]/a[1]/img[1]")
    expect(logo).to_be_visible()

    #rrlative xpath     //tagname[@attribute=value]
    logo=page.locator("//img[@alt='Tricentis Demo Web Shop']").to_be_visible()
    page.wait_for_timeout(5000)

    #xpath with contains
    products=page.locator("//h2//a[contains(@href,'computer')]")

    product_counts = products.count()  #4
    print("Product count :" , product_counts )
    #assertions for count
    expect(products).to_have_count(product_counts)

    #grab title of 1st 
    #in selenium get.text() == text_content()
    print("1st computer product among the 4 :",  products.first.text_content())
    print("last compmuter product among the 4",  products.last.text_content())
    print("N-th computer product:", products.nth(3).text_contemt())
    #In Playwright, nth() is used when a locator matches multiple elements and you want to select a specific one by its index.
    
    #print all titles using looping statement
    product_titles = products.all_text_contents()
    print("Product titles :",product_titles)

    print("printing product titles using looping statement......")
    for i in product_titles:
        print(i)

    #xpath with starts-with()
    building_products = page.locator("//h2//a[starts-with(@href,'/build')]")
    print("count of building products :", building_products.count())
    expect(building_products).to_have_count(building_products.count())

    #xpath with text() - is representing inner text of the eleement
    registration_link =page.locator("//a[text()='Register']")
    expect(registration_link).to_be_visible
    page.wait_for_timeout(5000)

    #xpath with last function
    googleLink=page.locator("//div[@class='column follow-us']//li[last()]")
    expect(googleLink).to_have_text("Google+")

    #xpath with position
    twitterLink= page.locator("//div[@class='column follow-us']//li[2]")
    expect(twitterLink).to_have_text("Twitter")
import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def verify_SingleSelect_dropdown(page:Page):
    page.goto("https://demowebshop.tricentis.com/")

    #locate all the product titles
    products=page.locator("h2.product-title") #6 products

    #1. inner_text() vs text_content()
    print("using innerText() ===>", products.nth(1).inner_text())   #returns actuall text
    print("using text_content()==> ", products.nth(1).text_content())   #return content with special char and spaces. To avoid 
    #this we can use strip 
    
    count=products.count()
    for i in range(count):
        #product_name=products.nth(i).text_content()
        print(product_name.strip())     #if I use text.content...we use strip to remove extra space and special character
        product_name=products.nth(i).inner_text()
        print(product_name)


    #2. all_inner_texts() vs all_text_contents()
    product_names = products.all_text_contents() #give unwanted special char and space
    product_names = products.all_inner_text()       #use this
    print(product_names)
    
    product_names_trimes = [text.strip() for text in product_names]
    print(product_names_trimes)

    #3. all()
    product_locators = products.all()
    print(product_locators[0].inner_text())

    for prod_loc in product_locators:
        print(prod_loc.inner_text())

    for i in range(len(product_locators)):
        print(product_locators[i].inner_text())
        
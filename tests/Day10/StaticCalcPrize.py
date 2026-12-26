import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def Verify_StaticTable(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    headers = page.locator("//table[@name='BookTable']//th").all_text_contents()

    price_index = headers.index("Price") + 1

    rows = page.locator("//table[@name='BookTable']//tr[position()>1]")

    total = 0

    for i in range(rows.count()):
        price = rows.nth(i).locator(f"td:nth-child({price_index})").text_content()
        total += int(price)

    print("Total Price =", total)

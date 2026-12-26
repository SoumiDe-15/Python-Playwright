import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

@pytest.marker.skip         #this fixture is to skip the execution of this function
def Verify_Dynamic_Table(page:Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")

    #by default 100 pages are showing
    #here we dont know where to stop. so we will use while loop
    #logic for pagination
    
    has_more_pages=True
    while has_more_pages:
        rows=page.locator('#example tbody tr').all()    #this will read all rows
        for row in rows:
            print(row.inner_text()) #read all t he rows
        page.wait_for_timeout(3000)     #each page will wait for 3sec

        next_button=page.locator("button[aria-label='Next']")
        is_disabled = next_button.get_attribute("class")

        if "disabled" in is_disabled:       #if this condition is right. then no omre iteration will happen
            has_more_pages=False
        else:                           #or else this will click on next button
            next_button.click()

def test_filetr_rows(page:Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")
   
    #if 10 we select. Then 10 rows should be there
    #if 25 we select. Then 25 rows should be there
    dropdown = page.locator("//select[@id='dt-length-0']")
    dropdown.select_option(label="25")

    rows=page.locator('#example tbody tr')
    print("number of rows filtered :", rows.count())
    expect(rows).to_have_count(25)
    
    

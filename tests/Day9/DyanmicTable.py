#every dyanmic table has different behavior 

import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def Verify_Dynamic_Table(page:Page):
    page.goto("https://practice.expandtesting.com/")
    
    #rows and coloumn is inter changing
    table=page.locator("//div[@class='table-responsive']")

    #get all rows from the table in list format
    rows = page.locator("table.table tbody tr").all()

    for i in range(rows.count()):
        cells =rows.nth(i).locator("td")

        row_data = []
        for j in range(cells.count()):
            row_data.append(cells.nth(j).inner_text())

        print(row_data)

##################################################
#print rows data without list format
    rows=page.locator("table.table tbody tr ")
    rows_count=rows.count()
    print(f"Total Rows: {rows_count}")
    for i in range(rows_count):
        row_text=rows.nth(i).inner_text()
        print(row_text)

#validtae: Chrome CPU and CPU value of chrome should be same
    CPU_load="" #now outside of for loop also we cal access this variable. or else we cannot access 
    #as below if process, CPU_load we cannot access outside the for loop.
    
    for row in rows:
        process_name= row.locator("td").nth(0).inner_text() #brwser name
        if process_name=="Chrome":
            CPU_load=row.locator("td:has-text('%')").inner_text()
            print("CPU load of chrome", CPU_load )
            break
    expect(page.locator('#chrome-cpu')).to_contain_text(CPU_load)
    page.wait_for_timeout(5000)
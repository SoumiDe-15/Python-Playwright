#dyanamic table
#pagination table
#static table

import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def Verify_StaticTable(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    
    #get the locator of whole table
    table=page.locator("table[name='BookTable'] tbody")
    expect(table).to_be_visible()

    #count number of rows in a table
    rows=page.locator("//table[@name='BookTable']//tr")
    rows_count=rows.count()
    expect(rows).to_have_count(rows_count)
    print("Number of rows in a table: ", rows_count)

    #count total number of coloumns in a tbale
    coloumn = page.locator("//table[@name='BookTable']//th")
    coloumn_count= coloumn.count()
    print("total number of count of coloumn is: ", coloumn_count )
    expect(coloumn).to_have_count(coloumn_count)

    #get all coloumn names
    for  i in range(coloumn_count):
        print(coloumn.nth(i).text_content())
        
# outout:
# BookName
# Author
# Subject
# Price

    #print all values from the Author coloumn
    authors= page.locator("//table[@name='BookTable']//tr/td[2]")
    for i in range(authors.count()):
        print(authors.nth(i).text_content())

# output:
# Amit
# Mukesh
# Animesh
# Mukesh
# Amod
# Amit

    #read all data from second row : java,Mukesh, java, 500
    row2 = page.locator("//table[@name='BookTable']//tr[2]")
    for i in range(row2.count()):
        print(row2.nth(i).text_content())

    expect(row2).to_have_text(['Learn Selenium','Amit','Selenium','300'])

    #read all the data from the table (excluding header)
    rows = page.locator("//table[@name='BookTable']//tr")
    for i in range(1, rows.count()):  # start from index 1
        print(rows.nth(i).text_content())  


    #print book names where author is 'Mukesh'
    books = page.locator("//table[@name='BookTable']//tr[td[2]='Mukesh']/td[1]")
    for i in range(books.count()):
        print(books.nth(i).text_content())


    row_count = page.locator("//table[@name='BookTable']//tr").count()

#we can use below loop process and if condition also 

    # for r in range(2, row_count + 1):
    #     author = page.locator(f"//table[@name='BookTable']//tr[{r}]/td[2]").text_content()
    #     if author == "Mukesh":
    #         book = page.locator(f"//table[@name='BookTable']//tr[{r}]/td[1]").text_content()
    #         print(book)
    
    #find the total of the prices present in the table
    
    total_price=0
    for i in rows[1:]:
        price = i.locator('td').nth(3).inner_text()
        total_price+=int(price)
    print("total price: ", total_price)
    
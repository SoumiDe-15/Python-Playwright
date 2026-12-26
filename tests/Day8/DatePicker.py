import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def select_date(page,target_year,target_month,target_date,is_future):
    while True:     #this while loop will select month and year
        
        current_month=page.locator(".ui-datepicker-month").text_content()
        current_year  = page.locator("ui-datepicker-year").text_content()
       
        if current_month== target_month and current_year==target_year:
            break
        #in this above case, we don't need to go forward and backward
        
        if is_future==True:     #we need to get the element
            page.locator(".ui-datepicker-next").click()     #for future date
        else:
            page.locator(".ui-datepicker-prev").click()     #for past date

    #capture all dates
    all_dates = page.locator(".ui-datepicker-calendar td").all()
    #selecting date from date picker
    for dt in all_dates:
        date_text=dt.inner_text()
        if(date_text==target_date):
            dt.click()
            break

def Verify_DatePicker_element(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    date_input = page.locator("#datepicker")
    
#approach1:
    # datePicker1 = page.locator("#datepicker")
    # datePicker1.fill("10/15/2016")       #approach 1
    # expect(datePicker1).to_have_value("10/15/2016")
    # page.wait_for_timeout(5000)

#approach2:
#pass page as a parameter
#if past year, then put is_future as Fasle. To click on prepvious
    is_future =True
    year="2026"
    month="October"
    date="15"

    date_input.click()      #open datepicker
    select_date(page,year,month,date,is_future) 
    print("select date ====>", date_input.inner_text())
    expect(date_input).to_have_value("10/15/2016")
    page.wait_for_timeout(5000)
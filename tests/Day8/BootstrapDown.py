#check out date should be greater than check in date
#since this is travel application, there is no concept of past. Only future date is possible

import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

#if we write seperate function for select_checkinDate then this can be re-usable
# function for chekin date only

def select_checkinDate(page, year, month, day):
    while True:
        page.get_by_test_id("date-display-field-start").click()
        checkin_month_year = page.locator("//h3[starts-with(@id,'bui-calendar-month-')]").nth(0).inner_text()

        print(checkin_month_year)  #december,2026
        #we cannot compare string and number together. we need to split this in 2 part. Split function
        
        current_month,current_year =checkin_month_year.split(" ")
        
        #if there are 2 varianles, then take 2 variables.
        #1st value store in current_month, 2nd value store in current_year
        # important = we need to compare cureent month, date and year

        if current_month==month and current_year==year:
            break          #as there is no past date. we will click on next month
        else:
            page.locator("//button[@aria-label='Next month']").click()

    all_date = page.locator("table.b8fcb0c66a td").nth(0).all()
    for date in all_date:
        if date.inner_text()==day:
            date.click()
            break

#function for checkout date

def select_checkoutDate(page, year, month, day):
    while True:
        page.get_by_test_id("date-display-field-start").click()
        checkout_month_year = page.locator("//h3[starts-with(@id,'bui-calendar-month-')]").nth(1).inner_text()

        print(checkout_month_year)  #december,2026
        #we cannot compare string and number together. we need to split this in 2 part. Split function
        
        current_month,current_year =checkout_month_year.split(" ")
        
        #if there are 2 varianles, then take 2 variables.
        #1st value store in current_month, 2nd value store in current_year
        # important = we need to compare cureent month, date and year

        if current_month==month and current_year==year:
            break          #as there is no past date. we will click on next month
        else:
            page.locator("//button[@aria-label='Next month']").click()

    all_date = page.locator("table.b8fcb0c66a td").nth(1).all()
    for date in all_date:
        if date.inner_text()==day:
            date.click()
            break


def verify_Bootstrap_DatePicker(page:Page):
    page.goto("https://www.booking.com/")
    #click on  date picker 
    page.get_by_test_id("date-display-field-start").click()
    
    #only future date is possible
    #for this below 2 select_check... we have create functions
    select_checkinDate(page,"2026","December","17")
    select_checkoutDate(page,"2026","October","25")

 
    checkin_text = page.locator("span[data-testid='date-display-field-start']").inner_text()
    checkout_text = page.locator("span[data-testid='date-display-field-end']").inner_text()

    print("checkin date", checkin_text)
    print("checkout date", checkout_text)

    #assertion of checkin and checkout date
    expect(page.locator("span[data-testid='date-display-field-start']")).to_contain_text(checkin_text)
    expect(page.locator("span[data-testid='date-display-field-end']")).to_contain_text(checkout_text)

    page.wait_for_timeout(5000)
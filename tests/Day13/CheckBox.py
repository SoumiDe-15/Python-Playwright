import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def verify_CheckBox(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #select specific checkboxes sunday
    sundayCheckBox=page.get_by_label("Sunday")
    sundayCheckBox.check()
    expect(sundayCheckBox).to_be_checked()
    page.wait_for_timeout(5000)

    #2. count number of checkboxes
    # -mention all checkboxes in list collection
    days=['Sunday','Monday', 'Tuesday','Wednesday','Thursday','Friday','Saturday']
    checkboxes=[]

    #sstep2
    ##have captured all the checkBoxes
    for i in days:
        checkbox=page.get_by_label(i)
        checkboxes.append(checkbox)
    checkboxes=[page.get_by_label(i) for  i in days]
    print("total number of checkboes", len(checkboxes))

    #step3 Assert each checkes are selectud
    for i in checkboxes:
        i.check()
        expect(i).to_be_checkded()
    page.wait_for_timeout(5000)

    #step4 select or unselect last 3 checkboxes from the list for i in checkbox[-3:]:
    for i in checkboxes[-3:]:
        i.unchecked()
        expect(i).not_to_be_checkded()
    page.wait_for_timeout(5000)

    #step5 toggle checkboxes..means convert check to uncheck vice versa...need to assert all checkboes. Few are selected.n few r unselected
    for i in checkbox:
        if i.is_checked():
            checkbox.uncheck()
            expect(i).not_to_be_checkded()
        else:
            i.check()
            expect(i).to_be_checked()
            
    page.wait_for_timeout(5000)

    #step6 want to select randomly check checkboxes
    # check 1,3,6. starts from 0
    indexes=[1,3,6]

    #step6 Randomly check boxes - check 1,3,6 checkboxes
    indexes = [1,3,6]
    for i in indexes:
        checkboxes[i].check()
        expect(checkboxes[i]).to_be_checked()
    page.wait_for_timeout(5000)

    #step7: select checkboxes based on the label/input value

    weekday="Friday"
    for label in days:
        if label==weekday:
            checkbox=page.get_by_label(label)
            checkbox.check()
            expect(checkbox).to_be_checked()
            


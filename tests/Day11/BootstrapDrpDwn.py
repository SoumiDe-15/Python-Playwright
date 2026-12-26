# for Bootstrap element thee is no select tag. These are non static
#the autosuggetion drop down in gogle search is example of bootstrap drp down
#we cannot inspect those options. And we cannot see those actions in inspect element in dom


def verify_SingleSelect_dropdown(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox",name="Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    login = page.get_by_role("button", name="Login")
    login.click()

    #click on the PIM
    PIM= page.get_by_role("link", name="PIM").click()

    #click on job title drp down
    #page.locator("form i").nth(3).click()
    #job_title_drpdwn = page.locator("div.oxd-select-text").nth(1).click()
    job_title_drpdwn = page.locator("i.oxd-icon.bi-caret-down-fill.oxd-select-text--arrow").nth(2)
    job_title_drpdwn.click()

    #capture all the options from the drp down
    options=page.locator("div[role='listbox'] span")
    count=options.count()
    
    print("NUmber of options in the list", count)
    expect(options).to_have_count(count)     #assertions for counting the options.
    #how much count are we expecting that number as count we have mentioned in the bracket
    
    page.wait_for_timeout(5000)

    #print all teh options
    print("print all the options from the drp down ===>", options.all_text_contents())

    #print all the options using loop
    for i in range(count):
        print(options.nth(i).text_content())

    #using loop print all the content in list box
    for i in range(count):
        text=options.nth(i).inner_text()
        print("options to be selected ===>", text)
        if text=='Automation Tester':
        # if text=='Finance Manager':
            print("matching successfull")
            options.nth(i).click()
            break

    #in bootstrap 54th line wouldn't work 
    #selected_value = page.locator("form i").nth(2).input_value()    #capture selected value
    print(options.nth(i).text_content())
    page.wait_for_timeout(5000)
    #select option from the drop down
    
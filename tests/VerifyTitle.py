# write a playwright script to launch a browser, go to facebook, enter login details and
# and verify the title


from playwright.sync_api import sync_playwright # type: ignore

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome",headless=False)
    page = browser.new_page()
    page.goto("https://www.facebook.com/")
    page.get_by_label("Email address or mobile number").fill("Soumi")
    # use the Password label to fill the password
    page.get_by_label("Password").fill("soumi246#1")
    # click the Log in button and print the page title
    page.get_by_text('Log in').click()
    print("[page title of the page after login",page.title())
    
#Verification of title
    if page.title=="Log in to Facebook":
        print("verified successfuly")
    else:
        print("not verified")
    browser.close()
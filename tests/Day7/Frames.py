#frames is a groupp of elements

import time
import re
import pytest
from playwright.sync_api import Page ,expect    #type: ignore

def test_simpleAlert(page:Page):
    page.goto("https://ui.vision/demo/webtest/frames/")    

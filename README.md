# Python-Playwright Learning Repository

This repository is a collection of browser automation and end-to-end testing examples written while learning Playwright with Python and pytest. It also includes a small TypeScript Playwright Test example and the shared Playwright Test configuration used for the Node.js test.

The examples demonstrate browser setup, pages and contexts, locators, assertions, forms, dropdowns, dialogs, frames, tables, pagination, date pickers, and asynchronous Playwright usage.

## Technology Used

- **Python 3** for browser automation scripts
- **Playwright for Python** for browser control and assertions
- **pytest** for discovering and running Python test functions
- **pytest-playwright** fixtures such as `page` and `playwright`
- **Node.js and TypeScript** for the sample Playwright Test specification
- **Playwright Test** for Chromium, Firefox, and WebKit

## Repository Structure

```text
Python-Playwright/
|-- README.md
|-- package.json
|-- playwright.config.ts
|-- tests/
|   |-- Example.py
|   |-- Title.py
|   |-- VerifyTitle.py
|   |-- Pytest.py
|   |-- confest.py
|   |-- example.spec.ts
|   |-- Day4/
|   |-- Day7/
|   |-- Day8/
|   |-- Day9/
|   |-- Day10/
|   |-- Day11/
|   |-- Day12/
|   |-- Day13/
|   |-- Day14/
|   |-- Day15/
|   |-- Day16/
|   `-- Day17/
`-- .venv/
```

`.venv/` is a local Python virtual environment and is normally excluded from source control.

## Setup

### 1. Install Python dependencies

Create a virtual environment and install Playwright and pytest support:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install playwright pytest pytest-playwright pytest-asyncio pytest-html
python -m playwright install
```

### 2. Install Node.js dependencies

The TypeScript example is separate from the Python examples:

```powershell
npm install
npx playwright install
```

`npx playwright install` downloads the Chromium, Firefox, and WebKit browser binaries used by the Node.js Playwright configuration.

## Running the Examples

### Run a standalone Python script

Examples using `sync_playwright()` can be run directly:

```powershell
python tests\Example.py
python tests\Title.py
python tests\VerifyTitle.py
```

These scripts launch a browser, open a website, perform an action, print a result, and close the browser.

### Run pytest examples

Run all Python test functions in the repository:

```powershell
pytest tests -q
```

Run one file:

```powershell
pytest tests\Day17\example.py -q
```

Run one test:

```powershell
pytest tests\Day17\example.py::test_has_title -q
```

pytest discovers functions whose names begin with `test_`. Several teaching examples use `Verify_` or `verify_` names and therefore are not collected unless a naming rule or rename is added.

### Run the TypeScript Playwright Test

```powershell
npx playwright test
```

Open the HTML report:

```powershell
npx playwright show-report
```

Run only Chromium:

```powershell
npx playwright test --project=chromium
```

## Playwright Configuration

[playwright.config.ts](playwright.config.ts) configures:

- Test directory: `./tests`
- Parallel execution: enabled
- CI-only retries: two retries
- CI-only worker limit: one worker
- HTML reporter
- Trace capture: `on-first-retry`
- Chromium using Desktop Chrome settings
- Firefox using Desktop Firefox settings
- WebKit using Desktop Safari settings

The base URL and local web-server settings are currently commented out.

## Python and pytest Setup

[tests/confest.py](tests/confest.py) provides a pytest reporting hook that captures screenshots on failed or expected-failure test calls when a `page` fixture is available. Screenshots are stored in `screenshots/` and attached to an HTML pytest report when pytest-html is active.

Use the `pytest-html` option when generating an HTML report:

```powershell
pytest tests -q --html=report.html --self-contained-html
```

## Topic Guide

### Day 4: Browser Context and Multiple Pages

[tests/Day4/BrwContext.py.py](tests/Day4/BrwContext.py.py) demonstrates:

- Receiving the `playwright` fixture
- Launching Chromium
- Creating a browser context
- Creating multiple pages in the same context
- Opening Playwright and Selenium documentation pages
- Using title assertions

### Day 7: Alerts and Frames

[tests/Day7/Alert.py](tests/Day7/Alert.py) demonstrates simple, confirmation, and prompt dialogs. It registers a dialog event handler and uses `accept()` or `dismiss()`, and validates text after the interaction.

[tests/Day7/Frames.py](tests/Day7/Frames.py) contains the starting structure for frame automation on UI Vision's demo frame page.

### Day 8: Date and Travel-Date Pickers

[tests/Day8/DatePicker.py](tests/Day8/DatePicker.py) demonstrates navigating a jQuery-style date picker month-by-month and selecting a target date.

[tests/Day8/BootstrapDown.py](tests/Day8/BootstrapDown.py) demonstrates reusable functions for choosing future check-in and check-out dates on Booking.com and asserting the selected date fields.

### Day 9: Dynamic Tables and Pagination

[tests/Day9/DyanmicTable.py](tests/Day9/DyanmicTable.py) reads dynamic table rows, extracts cells, prints process data, and compares the displayed Chrome CPU value with the table value.

[tests/Day9/Pagination.py](tests/Day9/Pagination.py) demonstrates iterating through table pages and changing the DataTables page length to filter row counts.

### Day 10: Static Tables

[tests/Day10/StaticTable.py](tests/Day10/StaticTable.py) covers row and column counts, headers, individual columns, individual rows, filtered author records, and table-text assertions.

[tests/Day10/StaticCalcPrize.py](tests/Day10/StaticCalcPrize.py) extracts price cells from a static table and calculates the total price.

### Day 11: Dropdowns and Element Text Methods

[tests/Day11/BootstrapDrpDwn.py](tests/Day11/BootstrapDrpDwn.py) logs in to the OrangeHRM demo and demonstrates selecting an option from a Bootstrap-style listbox.

[tests/Day11/PwMethod.py](tests/Day11/PwMethod.py) compares `inner_text()` and `text_content()`, `all_inner_text()` and `all_text_contents()`, and the `all()` locator collection.

### Day 12: Select Lists

[tests/Day12/Dropdown.py](tests/Day12/Dropdown.py) demonstrates selecting native dropdown options by text, value, and index.

[tests/Day12/MultiselectDrpDwn.py](tests/Day12/MultiselectDrpDwn.py) demonstrates selecting multiple native dropdown options by label, value, and index.

[tests/Day12/SortedList.py](tests/Day12/SortedList.py) compares original dropdown text with a sorted copy to check list order.

### Day 13: Input Boxes, Radio Buttons, and Checkboxes

[tests/Day13/inputBox.py](tests/Day13/inputBox.py) demonstrates visibility and enabled assertions, attribute checks, filling text, and reading the entered value.

[tests/Day13/RadioButton.py](tests/Day13/RadioButton.py) demonstrates radio-button visibility, enabled state, checked state, and selection.

[tests/Day13/CheckBox.py](tests/Day13/CheckBox.py) demonstrates individual and bulk checkbox selection, unchecking, toggling, random selection, and label-based selection.

### Day 14: XPath

[tests/Day14/DynamicXpath.py](tests/Day14/DynamicXpath.py) demonstrates selecting an element whose displayed text changes between `START` and `STOP`.

[tests/Day14/xpath.py](tests/Day14/xpath.py) demonstrates absolute and relative XPath, `contains()`, `starts-with()`, `text()`, `last()`, `position()`, and result collection methods.

### Day 15: CSS Selectors

[tests/Day15/CSSSelctor.py](tests/Day15/CSSSelctor.py) demonstrates CSS locators based on tag and ID, tag and class, attributes, and combined tag/class/attribute selectors.

### Day 16: Playwright Locator Methods

[tests/Day16/Locators.py](tests/Day16/Locators.py) demonstrates:

- `get_by_alt_text()`
- `get_by_text()`
- `get_by_role()`
- `get_by_label()`
- `get_by_placeholder()`
- `get_by_title()`
- `get_by_test_id()`
- Locating and validating visible elements
- Routing a page response to make an example deterministic

### Day 17: pytest Fixtures and Page Assertions

[tests/Day17/example.py](tests/Day17/example.py) contains pytest fixtures-compatible tests that navigate to Playwright's website, assert the page title, follow the `Get started` link, and validate the Installation heading.

[tests/Day17/login.py](tests/Day17/login.py) demonstrates Playwright documentation page navigation, URL assertions, and title printing.

## Standalone and General Examples

- [tests/Example.py](tests/Example.py) launches Chromium visibly, opens Google, and prints the page title.
- [tests/Title.py](tests/Title.py) launches Chromium visibly, opens Google, and prints the title.
- [tests/VerifyTitle.py](tests/VerifyTitle.py) launches Chrome, opens Facebook, fills credentials, submits the login form, and performs a title check.
- [tests/Pytest.py](tests/Pytest.py) demonstrates synchronous and asynchronous Playwright, the `page` fixture, Google search interaction, URL/title assertions, and an async browser test.
- [tests/example.spec.ts](tests/example.spec.ts) is the Node.js TypeScript Playwright Test equivalent of the basic title and navigation example.

## Current Script Notes and Known Limitations

This is a learning repository, so not every script is currently self-contained or production-ready:

- Most examples use public demo websites. Those sites can change their labels, selectors, dates, authentication, or availability.
- Several test functions are named `Verify_*` or `verify_*`, while pytest discovery only automatically runs names beginning with `test_` (for example, rename them to `test_verify_*`).
- [tests/confest.py](tests/confest.py) is misspelled as `confest.py`; pytest normally discovers only `conftest.py`, so rename it if screenshot hooks should run automatically.
- [tests/Day4/BrwContext.py.py](tests/Day4/BrwContext.py.py) has an extra `.py` suffix.
- Some code contains intentional or accidental typos in API names, selectors, expected text, and variables, including `to_be_checkded`, `to_be_contemt`, `unchecked`, `@pytest.marker.skip`, `@pytest.marks.skip`, and `checkbox`/`checkboxes` mismatches.
- Hard-coded credentials, dates, URLs, and product text should be reviewed before re-running external-site examples.
- [tests/Pytest.py](tests/Pytest.py) contains placeholder strings such as `same URL`, `Same URL`, and `ame URL ` that will fail until replaced with real values.
- [tests/VerifyTitle.py](tests/VerifyTitle.py) compares `page.title` as a method instead of calling `page.title()`.
- Date-picker scripts may require local date updates because their target dates are fixed.
- Some expected values in alert and table examples are placeholders or copied sample text.
- External demo login flows, such as OrangeHRM and Booking.com, may require network access and can introduce CAPTCHA or UI changes.
- The HTML Playwright reporter writes a report to the default `playwright-report/` location; pytest HTML output requires pytest-html.

## Assertions and Common Patterns

The repository uses the Playwright `expect` API in both Python and TypeScript:

```python
expect(page).to_have_title("Expected title")
expect(page).to_have_url("https://example.com/")
expect(locator).to_be_visible()
expect(locator).to_be_enabled()
expect(locator).to_be_checked()
expect(locator).to_have_text("Exact text")
expect(locator).to_contain_text("Partial text")
expect(locator).to_have_count(10)
```

Typical actions include:

```python
page.goto("https://example.com/")
page.get_by_role("button", name="Submit").click()
page.get_by_label("Username").fill("user")
page.get_by_placeholder("Search").fill("query")
page.locator("#dropdown").select_option("value")
```

## Recommended Practice for Running This Repository

1. Start with small examples such as [tests/Title.py](tests/Title.py), [tests/Day17/example.py](tests/Day17/example.py), or [tests/example.spec.ts](tests/example.spec.ts).
2. Activate the Python virtual environment before running pytest.
3. Confirm network access to the demo website used by a lesson.
4. Update fixed selectors and values if a demo website changes.
5. Rename misspelled or non-standard test files and functions if pytest does not collect them.
6. Use Playwright traces and screenshots to diagnose failed browser interactions.

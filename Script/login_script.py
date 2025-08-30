import pytest
from Pages.login_page import LoginPage
from utils.excel_reader import get_test_data

# Load test data from Excel
test_data = get_test_data(
    r"C:\Users\priya\PycharmProjects\Hotel_AutomationProject\Data\test_case.xlsx",
    "Sheet1"
)

@pytest.mark.parametrize(
    "url,username,password",
    [(row[0], row[1], row[2]) for row in test_data]  # only url, username, password
)
def test_login(driver, url, username, password):
    driver.get(url)

    login_page = LoginPage(driver)
    login_page.login(username, password)

    # Validation: check user has logged in
    assert "Search Hotel" in driver.page_source, "❌ Login failed!"
    print("✅ Login successful")

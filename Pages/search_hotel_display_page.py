from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class SearchHotelDisplayPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # Locators
        self.location = (By.ID, "location_0")
        self.check_in = (By.ID, "arr_date_0")
        self.check_out = (By.ID, "dep_date_0")
        self.no_room = (By.ID, "rooms_0")
        self.room_type = (By.ID, "room_type_0")
        self.select = (By.ID, "radiobutton_0")
        self.continue_btn = (By.ID, "continue")
        self.price_per_night = (By.ID, "price_night_0")
        self.total_price = (By.ID, "total_price_0")
        self.no_of_days = (By.NAME, "no_days_0")

        # Titles
        self.book_a_hotel_title = (By.XPATH, '(//td[@class="login_title"])[2]')
        self.booking_confirmation_title = (By.XPATH, '//td[@class="login_title"]')

    # ----------------- Utility Methods -----------------

    def _get_value(self, locator):
        """Wait for element and return its value attribute"""
        self.wait.until(ec.visibility_of_element_located(locator))
        return self.driver.find_element(*locator).get_attribute("value")

    def _click(self, locator):
        """Wait for element to be clickable and click"""
        elem = self.wait.until(ec.element_to_be_clickable(locator))
        elem.click()
        return elem

    # ----------------- Verification Methods -----------------

    def display_hotel_location(self, expected_location):
        displayed_location = self._get_value(self.location)
        assert displayed_location == expected_location, (
            f"Expected location {expected_location}, but found {displayed_location}"
        )
        print("✅ Location verified correctly.")

    def display_hotel_check_in_out(self, checkin_date, checkout_date):
        displayed_checkin = self._get_value(self.check_in)
        displayed_checkout = self._get_value(self.check_out)

        assert displayed_checkin == checkin_date, (
            f"Expected check-in {checkin_date}, but found {displayed_checkin}"
        )
        assert displayed_checkout == checkout_date, (
            f"Expected check-out {checkout_date}, but found {displayed_checkout}"
        )
        print("✅ Check-in and check-out dates verified correctly.")

    def display_hotel_no_room(self, expected_no_rooms):
        displayed_no_room = self._get_value(self.no_room)
        assert expected_no_rooms[:2] in displayed_no_room, (
            f"Expected rooms {expected_no_rooms}, but found {displayed_no_room}"
        )
        print("✅ No. of rooms verified correctly.")

    def display_room_type(self, expected_room_type):
        displayed_room_type = self._get_value(self.room_type)
        assert displayed_room_type == expected_room_type, (
            f"Expected room type {expected_room_type}, but found {displayed_room_type}"
        )
        print("✅ Room type verified correctly.")

    def display_verify_price_continue(self, expected_no_rooms):
        price_per_night = int(self._get_value(self.price_per_night).split(" ")[1])
        total_price = int(self._get_value(self.total_price).split(" ")[1])
        no_of_days = int(self._get_value(self.no_of_days)[:2])

        rooms = int(expected_no_rooms[:2])
        gst = 10
        calculated_total = rooms * no_of_days * price_per_night + gst

        assert calculated_total == total_price, (
            f"Price mismatch: Expected {calculated_total}, Found {total_price}"
        )
        print("✅ Total price verified correctly.")

        self._click(self.select)
        self._click(self.continue_btn)

    def verify_title_book_a_hotel(self):
        self.wait.until(ec.visibility_of_element_located(self.book_a_hotel_title))
        page_title = self.driver.find_element(*self.book_a_hotel_title).text.strip()

        assert page_title in self.driver.title, (
            f"Page title mismatch: {page_title} not in {self.driver.title}"
        )
        print("✅ Book a Hotel page title verified correctly.")

    def verify_title_booking_confirmation(self):
        self.wait.until(ec.visibility_of_element_located(self.booking_confirmation_title))
        page_title = self.driver.find_element(*self.booking_confirmation_title).text.strip()

        assert page_title in self.driver.title, (
            f"Page title mismatch: {page_title} not in {self.driver.title}"
        )
        print("✅ Booking Confirmation page title verified correctly.")

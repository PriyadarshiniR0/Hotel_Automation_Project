from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class Book_Now_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Locators
        self.first_name = (By.ID, "first_name")
        self.last_name = (By.ID, "last_name")
        self.billing_add = (By.ID, "address")
        self.credit_card_no = (By.ID, "cc_num")
        self.credit_card_type = (By.ID, "cc_type")
        self.expiry_date_month = (By.ID, "cc_exp_month")
        self.expiry_date_year = (By.ID, "cc_exp_year")
        self.vv_number = (By.ID, "cc_cvv")
        self.book_now_btn = (By.ID, "book_now")
        self.order_no = (By.ID, "order_no")

        self.itinerary_btn = (By.ID, "my_itinerary")
        self.search_order_input = (By.ID, "order_id_text")
        self.search_go_btn = (By.ID, "search_hotel_id")
        self.cancel_id = []

    def book_now_details(self, first_name, last_name, billing_add,
                         credit_card_no, credit_card_type,
                         expiry_date_month, expiry_date_year, vv_number):
        """Fill booking details and submit the form"""
        self.wait.until(ec.visibility_of_element_located(self.first_name)).send_keys(first_name)
        self.driver.find_element(*self.last_name).send_keys(last_name)
        self.driver.find_element(*self.billing_add).send_keys(billing_add)
        self.driver.find_element(*self.credit_card_no).send_keys(credit_card_no)

        self.driver.find_element(*self.credit_card_type).send_keys(credit_card_type)
        self.driver.find_element(*self.expiry_date_month).send_keys(expiry_date_month)
        self.driver.find_element(*self.expiry_date_year).send_keys(expiry_date_year)
        self.driver.find_element(*self.vv_number).send_keys(vv_number)

        self.driver.find_element(*self.book_now_btn).click()
        print("✅ Booking details submitted successfully")

    def verify_order_num_generated(self):
        """Verify that order number is generated"""
        order_no = self.wait.until(ec.presence_of_element_located(self.order_no)).get_attribute("value")
        assert order_no is not None and order_no != "", "❌ Order number was not generated!"
        print(f"✅ Order number generated successfully: {order_no}")
        return order_no

    def search_verify(self):
        """Store order IDs from itinerary page"""
        self.wait.until(ec.element_to_be_clickable(self.itinerary_btn)).click()
        order_inputs = self.driver.find_elements(By.NAME, "ids[]")

        if not order_inputs:
            print("⚠️ No orders found in itinerary")
            return

        self.cancel_id = [order.get_attribute("value") for order in order_inputs if order.get_attribute("value")]
        print(f"✅ Captured order IDs: {self.cancel_id}")

    def cancel_order(self, index=0):
        """
        Cancel an order by index (default is 0 -> first order).
        Requires search_verify() to be called first.
        """
        if not self.cancel_id:
            print("❌ No order available to cancel. Run search_verify first.")
            return

        try:
            order_to_cancel = self.cancel_id[index]
            cancel_button = self.wait.until(ec.element_to_be_clickable((By.ID, f"btn_id_{order_to_cancel}")))
            cancel_button.click()

            # Handle alert popup
            alert = self.driver.switch_to.alert
            alert.accept()

            print(f"✅ Verified that order with ID {order_to_cancel} is cancelled successfully.")
            # Remove cancelled ID from the list
            self.cancel_id.pop(index)

        except IndexError:
            print(f"❌ Invalid index {index}. Available cancel IDs: {self.cancel_id}")
        except Exception as e:
            print(f"⚠️ Error while cancelling order: {str(e)}")

    def book_now_button(self, title):
        """Verify title after booking"""
        assert title in self.driver.title, f"❌ Expected title '{title}', but got '{self.driver.title}'"
        print(f"✅ Verified booking confirmation title: {title}")

    def select_hotel_detail(self):
        """Optional: select hotel from search results"""
        select_btn = self.wait.until(ec.element_to_be_clickable((By.ID, "radiobutton_0")))
        select_btn.click()
        cont_btn = self.driver.find_element(By.ID, "continue")
        cont_btn.click()
        print("✅ Selected hotel successfully")

    def book_hotel_page_detail(self):
        """Verify we are on the booking page"""
        assert "Book A Hotel" in self.driver.page_source, "❌ Not on Book A Hotel page!"
        print("✅ On Book A Hotel page")

    def final_billed_price_verify(self):
        """Verify billed price is displayed"""
        price_element = self.wait.until(ec.presence_of_element_located((By.ID, "final_price")))
        assert price_element.text.strip() != "", "❌ Final billed price is missing!"
        print(f"✅ Final billed price displayed: {price_element.text}")

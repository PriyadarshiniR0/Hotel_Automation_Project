from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class Booked_Itinerary:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

        # Locators
        self.itinerary_link = (By.ID, "my_itinerary")
        self.search_order_input = (By.ID, "order_id_text")
        self.search_go_btn = (By.ID, "search_hotel_id")
        self.order_checkbox = (By.NAME, "ids[]")

    def my_itinerary_click(self):
        """Click the My Itinerary link"""
        self.wait.until(ec.element_to_be_clickable(self.itinerary_link)).click()
        print("✅ Navigated to My Itinerary page")

    def search_order(self, order_id):
        """Search for a specific order ID"""
        self.wait.until(ec.visibility_of_element_located(self.search_order_input)).clear()
        self.driver.find_element(*self.search_order_input).send_keys(order_id)
        self.driver.find_element(*self.search_go_btn).click()
        print(f"✅ Searched for order ID: {order_id}")

    def verify_order_in_list(self, order_id):
        """Verify an order ID is present in the list"""
        orders = self.driver.find_elements(*self.order_checkbox)
        order_ids = [order.get_attribute("value") for order in orders]
        assert order_id in order_ids, f"❌ Order ID {order_id} not found in itinerary!"
        print(f"✅ Verified order ID {order_id} is present in itinerary")

    def cancel_order(self, order_id):
        """Cancel a specific order by ID"""
        cancel_btn = self.wait.until(ec.element_to_be_clickable((By.ID, f"btn_id_{order_id}")))
        cancel_btn.click()

        # Accept alert
        alert = self.driver.switch_to.alert
        alert.accept()
        print(f"✅ Order ID {order_id} cancelled successfully")

    def get_all_order_ids(self):
        """Fetch all available order IDs from itinerary"""
        orders = self.wait.until(ec.presence_of_all_elements_located(self.order_checkbox))
        order_ids = [order.get_attribute("value") for order in orders if order.get_attribute("value")]
        print(f"✅ Fetched order IDs: {order_ids}")
        return order_ids

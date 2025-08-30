from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait


class SearchHotelPage:
    def __init__(self,driver):
        self.driver=driver
        self.location=(By.ID,'location')
        self.hotels=(By.ID,'hotels')
        self.room_type=(By.ID,"room_type")
        self.no_rooms=(By.ID,'room_nos')
        self.checkin_date=(By.ID,'datepick_in')
        self.checkout_date=(By.ID,'datepick_out')
        self.adult_room=(By.ID,'adult_room')
        self.child_room = (By.ID,'child_room')
        self.submit_btn=(By.ID,'Submit')
        # --------verify title search hotel--------------------
        self.search_hotel_title = (By.XPATH, '//td[@class="login_title"]')
        # --------verify title select hotel--------------------
        self.select_hotel_title = (By.XPATH, '//td[@class="login_title"]')
    def search_hotel(self,location,hotels,room_type,no_rooms,checkin_date,checkout_date,adult_room,child_room):
        wait=WebDriverWait(self.driver,10)

        Select(wait.until(ec.presence_of_element_located(self.location))).select_by_visible_text(location)
        Select(wait.until(ec.presence_of_element_located(self.hotels))).select_by_visible_text(hotels)
        Select(wait.until(ec.presence_of_element_located(self.room_type))).select_by_visible_text(room_type)
        Select(wait.until(ec.presence_of_element_located(self.no_rooms))).select_by_visible_text(no_rooms)

        checkin_field=wait.until(ec.element_to_be_clickable(self.checkin_date))
        checkin_field.send_keys(Keys.CONTROL+'a',Keys.BACKSPACE)
        checkin_field.send_keys(checkin_date)


        checkout_field=wait.until(ec.element_to_be_clickable(self.checkout_date))
        checkout_field.send_keys(Keys.CONTROL+'a',Keys.BACKSPACE)
        checkout_field.send_keys(checkout_date)


        Select(wait.until(ec.presence_of_element_located(self.adult_room))).select_by_visible_text(adult_room)
        Select(wait.until(ec.presence_of_element_located(self.child_room))).select_by_visible_text(child_room)

        wait.until(ec.element_to_be_clickable(self.submit_btn)).click()

    def verify_title_search_hotel(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(ec.visibility_of_element_located(self.search_hotel_title))
        tit = self.driver.find_element(*self.search_hotel_title)
        print(tit.text.strip())
        print(self.driver.title)
        if tit.text.strip()[:12] in self.driver.title:
            print("verified Title of search hotel Page reflects the page objective.")
        else:
            print("verified Title of search hotel Page not reflects the page objective.")

    def verify_title_select_hotel(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(ec.visibility_of_element_located(self.select_hotel_title))
        tit = self.driver.find_element(*self.select_hotel_title)
        print(tit.text.strip())
        print(self.driver.title)
        if tit.text.strip() in self.driver.title:
            print("verified Title of select hotel Page reflects the page objective.")
        else:
            print("verified Title of select hotel Page not reflects the page objective.")










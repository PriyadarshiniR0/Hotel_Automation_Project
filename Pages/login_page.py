from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    def __init__(self,driver):
        self.driver=driver
        self.username_input=(By.ID,"username")
        self.password_input=(By.ID,"password")
        self.login_btn=(By.ID,'login')



    def login(self,username,password):
        wait=WebDriverWait(self.driver,10)

        wait.until(ec.visibility_of_element_located(self.username_input)).send_keys(username)
        wait.until(ec.visibility_of_element_located(self.password_input)).send_keys(password)
        wait.until(ec.element_to_be_clickable(self.login_btn)).click()



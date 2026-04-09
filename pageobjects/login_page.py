from selenium.webdriver.common.by import By
from pageobjects.registration_page import registration_page_class

class login_page(registration_page_class):

    login_button_xpath = "//a[normalize-space()='Login']"
    enter_email_xpath = "//input[@id='email']"
    enter_password_xpath = "//input[@id='password']"
    click_login_button_xpath = "//button[@type='submit']"
    click_menu_button_Xpath = "//a[@role='button']"

    def click_login_button(self):
        self.driver.find_element(By.XPATH,self.click_login_button_xpath).click()

    def verify_menu_button_visbility(self):
        try:
            self.driver.find_element(By.XPATH,self.click_menu_button_Xpath).click()
            return "pass"
        except:
            return "fail"





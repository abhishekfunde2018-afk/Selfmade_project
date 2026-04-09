import pytest
from faker import Faker
from selenium import webdriver
from selenium.webdriver.common.by import By
from utilities.Readconfig import readconfig
from utilities.Logger import Logger_class
from pageobjects.registration_page import registration_page_class
from pageobjects.login_page import login_page


@pytest.mark.usefixtures("browser_setup")
class Test_user_profile :
    driver = None
    homeurl = readconfig.get_home_url()
    register_url = readconfig.get_register_url()
    login_url = readconfig.get_login_url()
    email = readconfig.get_email()
    password = readconfig.get_password()


    @pytest.mark.order(1)
    def test_verify_credkart_url_001(self):

        self.driver.get(self.homeurl)
        if self.driver.title == "Credkart":
            self.driver.save_screenshot(".\\Screenshots\\test_verify_credkart_url_001.png")
        else:
            self.driver.save_screenshot(".\\Screenshots\\test_verify_credkart_url_001.png")


    @pytest.mark.order(2)
    def test_credkart_registration_002(self):

        self.driver.get(self.register_url)
        fake_username = Faker().user_name()
        fake_email = Faker().email()
        password_data = "Credence_user_101@123"

        self.rp = registration_page_class(self.driver)
        self.rp.enter_name(fake_username)
        self.rp.enter_email(fake_email)
        self.rp.enter_password(password_data)
        self.rp.confirm_password(password_data)
        self.rp.click_register_button()
        self.driver.save_screenshot(f".\\Screenshots\\registration.png")

    @pytest.mark.order(3)
    def test_credkart_login_003(self):

        self.driver.get(self.login_url)
        self.lp = login_page(self.driver)
        self.lp.enter_email(self.email)
        self.lp.enter_password(self.password)
        self.lp.click_login_button()






















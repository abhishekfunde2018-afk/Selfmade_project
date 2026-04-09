import pytest
from faker import Faker
from selenium import webdriver
from selenium.webdriver.common.by import By
from pageobjects.login_page import login_page
from pageobjects.registration_page import registration_page_class
from utilities.XLUtils import excel_methods
from utilities.Readconfig import readconfig
from utilities.Logger import Logger_class

@pytest.mark.usefixtures("browser_setup")
class Test_user_profile :
    driver = None
    email = readconfig.get_email()
    password = readconfig.get_password()
    urll = readconfig.get_login_url()
    urlr = readconfig.get_register_url()
    log = Logger_class.get_logger()
    excel_path = ".\\Testdata\\credkart_logindata.xlsx"
    sheet_name = "Sheet1"

    def test_credkart_login_excel_004(self):
        self.lp = login_page(self.driver)
        self.rows = excel_methods.get_count_rows(self.excel_path,self.sheet_name)

        result_list = []
        for i in range(2,self.rows + 1):
            self.driver.get(self.urll)
            self.email = excel_methods.read_data_from_excel(self.excel_path,self.sheet_name,i,2)
            self.password = excel_methods.read_data_from_excel(self.excel_path,self.sheet_name,i,3)
            self.expected_result = excel_methods.read_data_from_excel(self.excel_path,self.sheet_name,i,4)

            self.lp.enter_email(self.email)
            self.lp.enter_password(self.password)
            self.lp.click_login_button()





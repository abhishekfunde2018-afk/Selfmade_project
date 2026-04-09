from selenium.webdriver.common.by import By

class registration_page_class:

    click_register_xpath = "//a[normalize-space()='Register']"
    text_name_xpath = "//input[@id='name']"
    text_email_id_xpath = "//input[@id='email']"
    text_password_xpath = "//input[@id='password']"
    text_confirm_password_xpath = "//input[@id='password-confirm']"
    register_button_click = "//button[@type='submit']"

    def __init__(self,driver):
        self.driver = driver

    def click_register(self):
        self.driver.find_element(By.XPATH,self.click_register_xpath).click()

    def enter_name(self,name):
        self.driver.find_element(By.XPATH,self.text_name_xpath).send_keys(name)

    def enter_email(self,email):
        self.driver.find_element(By.XPATH,self.text_email_id_xpath).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(By.XPATH,self.text_password_xpath).send_keys(password)

    def confirm_password(self,password):
        self.driver.find_element(By.XPATH,self.text_confirm_password_xpath).send_keys(password)

    def click_register_button(self):
        self.driver.find_element(By.XPATH,self.register_button_click).click()










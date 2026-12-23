from Pages.Basepage import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    username=(By.NAME,"username")
    password=(By.NAME,"password")
    login_btn=(By.XPATH,"//button[@type='submit']")

    
    def enter_username(self,text):
        self.enter_text(self.username,text)

    def enter_password(self,text):
        self.enter_text(self.password,text)

    def click_loginbtn(self):
        self.click_element(self.login_btn)



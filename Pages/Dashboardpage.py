from Pages.Basepage import BasePage
from selenium.webdriver.common.by import By

class DashboardPage(BasePage):
    dashboard_text=(By.XPATH,"//h6[contains(normalize-space(.), 'Dashboard')]")


    def is_dashboard_seen(self):
        return self.is_visible(self.dashboard_text)

    def get_dashboard_text(self):
        return self.get_text(self.dashboard_text)


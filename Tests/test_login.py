from Pages.Dashboardpage import DashboardPage
class Test_Login:

    def test_login(self,driver,loggedin):
        dashboard=DashboardPage(driver)
        assert dashboard.is_dashboard_seen, "Dashboard heading text is incorrect"



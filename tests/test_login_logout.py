import time

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestLoginLogout:

    def test_login_dashboard_notification_logout(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        dashboard = DashboardPage(driver)

        # Verify Dashboard
        assert dashboard.verify_dashboard_loaded()

        print("Login Successful")

        time.sleep(3)

        # Click Notification Bell
        dashboard.click_notification()

        print("Notification Opened")

        time.sleep(5)

        # Logout
        dashboard.click_logout()

        print("Logout Successful")

        time.sleep(3)

        # Verify back to Login Page
        assert "login" in driver.current_url.lower()

        print("Back to Login Page")

        time.sleep(5)
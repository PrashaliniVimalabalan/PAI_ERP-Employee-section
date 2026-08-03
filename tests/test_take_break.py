import time

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestTakeBreak:

    def test_take_break(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        time.sleep(3)

        dashboard = DashboardPage(driver)

        # Click Take Break
        dashboard.click_take_break()

        print("Take Break Clicked Successfully")

        # Wait for a few seconds
        time.sleep(5)

        # Logout
        dashboard.click_logout()

        print("Logout Successful")

        time.sleep(5)

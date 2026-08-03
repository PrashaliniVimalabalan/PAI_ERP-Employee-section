import time

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestSignOut:

    def test_sign_out(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        time.sleep(3)

        dashboard = DashboardPage(driver)

        dashboard.click_sign_out()

        print("Sign Out Clicked")

        time.sleep(5)

        dashboard.click_logout()

        time.sleep(5)
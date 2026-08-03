import time

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestSignIn:

    def test_sign_in(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        time.sleep(3)

        dashboard = DashboardPage(driver)

        dashboard.click_sign_in()

        print("Sign In Successful")

        time.sleep(5)

        dashboard.click_logout()

        time.sleep(5)
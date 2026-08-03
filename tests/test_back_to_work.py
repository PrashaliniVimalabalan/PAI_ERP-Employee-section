import time

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestBackToWork:

    def test_back_to_work(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        time.sleep(3)

        dashboard = DashboardPage(driver)

        dashboard.click_back_to_work()

        print("Back To Work Clicked")

        time.sleep(5)

        dashboard.click_logout()

        time.sleep(5)
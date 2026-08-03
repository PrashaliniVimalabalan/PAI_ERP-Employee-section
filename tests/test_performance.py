import time

from pages.login_page import LoginPage
from pages.performance_page import PerformancePage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestPerformance:

    def test_view_and_close_remarks(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        time.sleep(3)

        performance = PerformancePage(driver)

        performance.click_performance()

        print("Performance Page Opened")

        time.sleep(3)

        performance.click_view_remarks()

        print("Remarks Popup Opened")

        time.sleep(5)

        performance.close_remarks()

        print("Remarks Popup Closed")

        time.sleep(3)

        dashboard = DashboardPage(driver)

        dashboard.click_logout()

        print("Logout Successful")

        time.sleep(5)
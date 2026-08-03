import time

from pages.login_page import LoginPage
from pages.task_page import TaskPage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestTask:

    def test_open_close_task(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        time.sleep(3)

        task = TaskPage(driver)

        task.click_tasks()

        time.sleep(2)

        task.open_task()

        print("Task Popup Opened")

        time.sleep(5)

        task.close_task()

        print("Task Popup Closed")

        time.sleep(3)

        dashboard = DashboardPage(driver)

        dashboard.click_logout()

        print("Logout Successful")

        time.sleep(5)
import time

from pages.login_page import LoginPage
from pages.leave_page import LeavePage
from pages.dashboard_page import DashboardPage
from test_data.login_data import *


class TestLeave:

    def test_apply_leave(self, driver):

        login = LoginPage(driver)

        login.login(
            VALID_EMPLOYEE,
            VALID_PASSWORD
        )

        time.sleep(3)

        leave = LeavePage(driver)

        # Open Leave Page
        leave.click_leave_menu()

        time.sleep(2)

        # Apply Leave
        leave.click_apply_leave()

        time.sleep(2)

        # Select Leave Type
        leave.select_leave_type()

        time.sleep(1)

        leave.select_half_day()

        time.sleep(1)

        leave.click_half_day_submit()

        time.sleep(3)

        # Date
        leave.enter_date("07/28/2026")

        time.sleep(1)

        # Session
        leave.select_leave_session()

        time.sleep(1)

        leave.select_first_half()

        time.sleep(1)

        # Reason
        leave.select_reason()

        time.sleep(1)

        leave.select_emergency()

        time.sleep(1)

        # Upload PDF
        leave.upload_document(
            r"C:\Users\Dell\Documents\education.pdf"
        )

        time.sleep(2)

        # Final Submit
        leave.submit_leave()

        print("Leave Applied Successfully")

        time.sleep(5)

        # Logout
        dashboard = DashboardPage(driver)

        dashboard.click_logout()

        print("Logout Successful")

        time.sleep(5)
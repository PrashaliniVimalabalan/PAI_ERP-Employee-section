from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage:

    NOTIFICATION_BELL = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/header/div[2]'
    )

    SIGN_IN = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button[2]'
    )

    TAKE_BREAK = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button[1]'
    )

    

    LOGOUT_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[5]/span'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def verify_dashboard_loaded(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.NOTIFICATION_BELL)
        )

    def click_notification(self):
        self.wait.until(
            EC.element_to_be_clickable(self.NOTIFICATION_BELL)
        ).click()

    def click_sign_in(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SIGN_IN)
        ).click()

    def click_take_break(self):
        self.wait.until(
            EC.element_to_be_clickable(self.TAKE_BREAK)
        ).click()

    def click_back_to_work(self):
        self.wait.until(
            EC.element_to_be_clickable(self.TAKE_BREAK)
        ).click()


    def click_sign_out(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SIGN_IN)
        ).click()


    def click_logout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        ).click()
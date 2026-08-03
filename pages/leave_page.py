from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LeavePage:

    LEAVE_MENU = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[3]/span'
    )

    APPLY_LEAVE = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[1]/div/button/span[2]'
    )

    LEAVE_TYPE = (
        By.XPATH,
        '//*[@id="mp-leave-select"]'
    )

    HALF_DAY = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[1]/ul/li[2]'
    )

    HALF_DAY_SUBMIT = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[2]/button'
    )

    DATE = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[2]/div[1]/div/input[1]'
    )

    LEAVE_SESSION = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[2]/div[2]/div/button/span'
    )

    FIRST_HALF = (
        By.XPATH,
        '/html/body/div[2]/div[1]'
    )

    REASON = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[3]/div/div'
    )

    EMERGENCY = (
        By.XPATH,
        '/html/body/div[2]/div[2]'
    )

    FINAL_SUBMIT = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[3]/div/form/div[6]/button'
    )

    FILE_UPLOAD = (
        By.CSS_SELECTOR,
        "input[type='file']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click_leave_menu(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LEAVE_MENU)
        ).click()

    def click_apply_leave(self):
        self.wait.until(
            EC.element_to_be_clickable(self.APPLY_LEAVE)
        ).click()

    def select_leave_type(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LEAVE_TYPE)
        ).click()

    def select_half_day(self):
        self.wait.until(
            EC.element_to_be_clickable(self.HALF_DAY)
        ).click()

    def click_half_day_submit(self):
        self.wait.until(
            EC.element_to_be_clickable(self.HALF_DAY_SUBMIT)
        ).click()

    def enter_date(self, date):
        element = self.wait.until(
            EC.visibility_of_element_located(self.DATE)
        )
        element.clear()
        element.send_keys(date)

    def select_leave_session(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LEAVE_SESSION)
        ).click()

    def select_first_half(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FIRST_HALF)
        ).click()

    def select_reason(self):
        self.wait.until(
            EC.element_to_be_clickable(self.REASON)
        ).click()

    def select_emergency(self):
        self.wait.until(
            EC.element_to_be_clickable(self.EMERGENCY)
        ).click()

    def upload_document(self, file_path):
        self.driver.find_element(
            *self.FILE_UPLOAD
        ).send_keys(file_path)

    def submit_leave(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINAL_SUBMIT)
        ).click()
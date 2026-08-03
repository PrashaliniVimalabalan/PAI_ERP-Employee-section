from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    EMPLOYEE_ID = (
        By.XPATH,
         '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[2]/div/input'
    )

    PASSWORD = (
        By.XPATH,
        '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/div[3]/div/input'
    )

    LOGIN_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div/div/div/div/div/div[2]/div/button'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def enter_employee_id(self, employee_id):
        self.wait.until(
            EC.visibility_of_element_located(self.EMPLOYEE_ID)
        ).send_keys(employee_id)

    def enter_password(self, password):
        self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        ).send_keys(password)

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()

    def login(self, employee_id, password):
        self.enter_employee_id(employee_id)
        self.enter_password(password)
        self.click_login()
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TaskPage:

    TASK_MENU = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[2]'
    )

    OPEN_TASK = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[2]/div[1]/div[2]/div/div[1]/img'
    )

    CLOSE_BUTTON = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[3]/div/div[4]/button[1]'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click_tasks(self):
        self.wait.until(
            EC.element_to_be_clickable(self.TASK_MENU)
        ).click()

    def open_task(self):
        self.wait.until(
            EC.element_to_be_clickable(self.OPEN_TASK)
        ).click()

    def close_task(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CLOSE_BUTTON)
        ).click()
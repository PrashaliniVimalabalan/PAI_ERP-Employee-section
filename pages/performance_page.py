from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PerformancePage:

    PERFORMANCE_MENU = (
        By.XPATH,
        '//*[@id="root"]/div/div[1]/nav/a[4]/span'
    )

    VIEW_REMARKS = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[2]/div[1]/table/tbody/tr/td[8]/span'
    )

    CLOSE_REMARKS = (
        By.XPATH,
        '//*[@id="root"]/div/div[2]/div/div/div[4]/div/div[1]/button'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click_performance(self):
        self.wait.until(
            EC.element_to_be_clickable(self.PERFORMANCE_MENU)
        ).click()

    def click_view_remarks(self):
        self.wait.until(
            EC.element_to_be_clickable(self.VIEW_REMARKS)
        ).click()

    def close_remarks(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CLOSE_REMARKS)
        ).click()
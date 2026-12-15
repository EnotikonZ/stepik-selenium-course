import math

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


DEMO_URL = "https://suninjuly.github.io/explicit_wait2.html"
TARGET_PRICE = (By.XPATH, "//h5[normalize-space(.)='$100']")
BOOK_BUTTON = (By.XPATH, "//button[normalize-space(.)='Book']")


def main():
    with webdriver.Chrome() as browser:
        browser.get(DEMO_URL)
        wait = WebDriverWait(browser, 20)
        wait.until(EC.visibility_of_element_located(TARGET_PRICE))
        wait.until(EC.element_to_be_clickable(BOOK_BUTTON)).click()

        value = int(browser.find_element(By.ID, "input_value").text)
        answer = math.log(abs(12 * math.sin(value)))
        browser.find_element(By.ID, "answer").send_keys(str(answer))
        browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        alert = wait.until(EC.alert_is_present())
        print(alert.text)
        alert.accept()


if __name__ == "__main__":
    main()

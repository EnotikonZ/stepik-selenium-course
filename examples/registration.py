import argparse

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


REGISTRATION_URL = "https://suninjuly.github.io/registration1.html"


def check_registration(url):
    with webdriver.Chrome() as browser:
        browser.get(url)
        browser.find_element(By.CSS_SELECTOR, "form input.first[required]").send_keys("Ivan")
        browser.find_element(By.CSS_SELECTOR, "form input.second[required]").send_keys("Petrov")
        browser.find_element(By.CSS_SELECTOR, "form input.third[required]").send_keys("ivan@example.com")
        browser.find_element(By.CSS_SELECTOR, "form button[type='submit']").click()

        heading = WebDriverWait(browser, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "h1"))
        )
        assert heading.text == "Congratulations! You have successfully registered!", heading.text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check either Stepik training registration form.")
    parser.add_argument("url", nargs="?", default=REGISTRATION_URL)
    check_registration(parser.parse_args().url)

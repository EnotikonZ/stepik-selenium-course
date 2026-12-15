from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


PRODUCT_URL = "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
ADD_TO_BASKET = (By.CSS_SELECTOR, "#add_to_basket_form button[type='submit']")


def test_product_page_shows_add_to_basket_button(browser):
    browser.get(PRODUCT_URL)
    buttons = WebDriverWait(browser, 10).until(
        lambda driver: driver.find_elements(*ADD_TO_BASKET),
        "The product page did not show an add-to-basket button",
    )
    assert len(buttons) == 1, "Expected exactly one add-to-basket button"
    assert buttons[0].is_displayed(), "The add-to-basket button is hidden"

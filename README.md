# Stepik Selenium and Python exercises

Solutions for the Stepik course "Автоматизация тестирования с помощью Selenium и Python".

Install the dependencies into a Python environment with Chrome available:

    python -m pip install -r requirements.txt

Run the product-page test with a Spanish or French browser locale:

    python -m pytest --language=es test_items.py
    python -m pytest --language=fr test_items.py

Run the registration exercise against its original and changed forms:

    python examples/registration.py
    python examples/registration.py https://suninjuly.github.io/registration2.html

The changed form omits the required last-name field, so the second run is expected to raise a Selenium NoSuchElementException.

Run the explicit-wait exercise against the course's demo booking page:

    python examples/wait_for_price.py

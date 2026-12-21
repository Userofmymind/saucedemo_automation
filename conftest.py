import pytest
from playwright.sync_api import Playwright


@pytest.fixture(scope="session", autouse=True)
def _test_id_attribute(playwright: Playwright):
    # saucedemo uses data-test instead of the default data-testid
    playwright.selectors.set_test_id_attribute("data-test")

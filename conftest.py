import pytest
from playwright.sync_api import Playwright


@pytest.fixture(scope="session", autouse=True)
def _test_id_attribute(playwright: Playwright):
    # saucedemo uses data-test instead of the default data-testid
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str | None:
    # Overrides pytest-playwright's own base_url fixture, which triggers a
    # pytest 10 deprecation warning.
    return pytestconfig.getoption("base_url")

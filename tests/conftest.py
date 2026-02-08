"""
Pytest Configuration and Fixtures
Demonstrates: Pytest fixtures, driver setup/teardown, screenshot on failure
"""

import pytest
import os
from datetime import datetime
from utils.driver_factory import DriverFactory
from utils.logger import get_logger
from utils.helpers import load_test_data, save_screenshot


@pytest.fixture(scope="session")
def config():
    """
    Load configuration
    
    Demonstrates:
        - Session-scoped fixture
        - Configuration management
    """
    import json
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.json')
    with open(config_path, 'r') as f:
        return json.load(f)


@pytest.fixture(scope="session")
def logger():
    """
    Get logger instance
    
    Demonstrates:
        - Logging setup
        - Session-scoped logger
    """
    return get_logger(__name__)


@pytest.fixture(scope="function")
def driver(config, logger, request):
    """
    Create WebDriver instance with automatic cleanup
    
    Demonstrates:
        - Function-scoped fixture (new driver for each test)
        - Driver factory usage
        - Automatic teardown
        - Screenshot on failure
        - Fixture cleanup
    """
    logger.info(f"Setting up driver for test: {request.node.name}")
    
    # Create driver
    driver = DriverFactory.get_driver(
        browser=config.get('browser', 'chrome'),
        headless=config.get('headless', False)
    )
    
    # Maximize window
    driver.maximize_window()
    
    # Yield driver to test
    yield driver
    
    # Teardown: Screenshot on failure
    if request.node.rep_call.failed:
        logger.error(f"Test failed: {request.node.name}")
        if config.get('screenshot_on_failure', True):
            try:
                save_screenshot(driver, f"FAILED_{request.node.name}")
                logger.info("Failure screenshot captured")
            except Exception as e:
                logger.error(f"Failed to capture screenshot: {e}")
    
    # Quit driver
    logger.info("Tearing down driver")
    driver.quit()


@pytest.fixture(scope="session")
def test_data():
    """
    Load test data
    
    Demonstrates:
        - Test data loading
        - Data-driven testing support
    """
    return load_test_data()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test result for screenshot on failure
    
    Demonstrates:
        - Pytest hooks
        - Test result capture
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# Markers for test categorization
def pytest_configure(config):
    """
    Configure pytest markers
    
    Demonstrates:
        - Custom pytest markers
        - Test categorization
    """
    config.addinivalue_line("markers", "smoke: Quick smoke tests")
    config.addinivalue_line("markers", "regression: Full regression suite")
    config.addinivalue_line("markers", "navigation: Navigation tests")
    config.addinivalue_line("markers", "interaction: Interaction tests")
    config.addinivalue_line("markers", "comprehensive: Comprehensive concept coverage")

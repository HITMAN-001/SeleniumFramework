"""
NAVIGATION TESTS
Demonstrates: Page navigation, browser history, URL verification, link testing
"""

import pytest
import time
from selenium.webdriver.common.by import By
from pages import HomePage


@pytest.mark.navigation
class TestNavigation:
    """
    Navigation test class
    
    Demonstrates:
        - Page navigation
        - Browser history (back, forward)
        - URL verification
        - Link clicking
        - Page title verification
        - Multiple page objects
    """
    
    def test_navigate_to_all_pages(self, driver, logger):
        """
        Navigate through all main pages
        
        Demonstrates:
            - Sequential navigation
            - URL verification
            - Page object usage
        """
        logger.info("### TEST: Navigate to All Pages ###")
        
        home_page = HomePage(driver)
        
        # Open home page
        home_page.open()
        assert "candymapper.com" in driver.current_url.lower()
        logger.info(f"✓ Home page loaded: {driver.current_url}")
        
        # Close popup if present
        home_page.close_popup()
        
        # Navigate to Join Us
        if home_page.is_displayed(home_page.JOIN_US_LINK, timeout=5):
            home_page.navigate_to_join_us()
            time.sleep(2)
            assert "join-us" in driver.current_url.lower()
            logger.info(f"✓ Join Us page loaded: {driver.current_url}")
        
        # Go back to home
        driver.back()
        time.sleep(1)
        assert driver.current_url.endswith(".com/") or "candymapper.com" in driver.current_url
        logger.info("✓ Navigated back to home")
        
        # Navigate to Find My Candy
        if home_page.is_displayed(home_page.FIND_CANDY_LINK, timeout=5):
            home_page.navigate_to_find_candy()
            time.sleep(2)
            logger.info(f"✓ Find My Candy page loaded: {driver.current_url}")
        
        # Go back
        driver.back()
        time.sleep(1)
        logger.info("✓ Navigated back to home")
        
        logger.info("✅ Navigation test completed successfully")
    
    def test_browser_navigation_controls(self, driver, logger):
        """
        Test browser navigation controls
        
        Demonstrates:
            - driver.get()
            - driver.back()
            - driver.forward()
            - driver.refresh()
        """
        logger.info("### TEST: Browser Navigation Controls ###")
        
        home_page = HomePage(driver)
        
        # Navigate to home
        home_page.open()
        home_url = driver.current_url
        logger.info(f"Initial URL: {home_url}")
        
        # Close popup
        home_page.close_popup()
        
        # Navigate to another page
        if home_page.is_displayed(home_page.JOIN_US_LINK, timeout=5):
            home_page.navigate_to_join_us()
            time.sleep(2)
            join_us_url = driver.current_url
            logger.info(f"Navigated to: {join_us_url}")
            
            # Test back
            driver.back()
            time.sleep(1)
            assert driver.current_url == home_url
            logger.info("✓ Back navigation works")
            
            # Test forward
            driver.forward()
            time.sleep(1)
            assert driver.current_url == join_us_url
            logger.info("✓ Forward navigation works")
            
            # Test refresh
            driver.refresh()
            time.sleep(1)
            assert driver.current_url == join_us_url
            logger.info("✓ Page refresh works")
        
        logger.info("✅ Browser navigation controls test completed")
    
    def test_get_all_navigation_links(self, driver, logger):
        """
        Get and verify all navigation links
        
        Demonstrates:
            - Finding multiple elements
            - Link text extraction
            - List operations
        """
        logger.info("### TEST: Get All Navigation Links ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        # Get all navigation links
        nav_links = home_page.get_all_navigation_links()
        logger.info(f"Found {len(nav_links)} navigation links:")
        
        for i, link_text in enumerate(nav_links, 1):
            logger.info(f"  {i}. {link_text}")
        
        assert len(nav_links) > 0, "No navigation links found"
        logger.info("✅ Navigation links test completed")
    
    def test_page_titles(self, driver, logger):
        """
        Verify page titles
        
        Demonstrates:
            - driver.title property
            - Title verification
        """
        logger.info("### TEST: Page Titles ###")
        
        home_page = HomePage(driver)
        
        # Home page title
        home_page.open()
        home_title = driver.title
        logger.info(f"Home page title: '{home_title}'")
        assert "CandyMapper" in home_title
        
        home_page.close_popup()
        
        # Navigate and check other page titles
        if home_page.is_displayed(home_page.JOIN_US_LINK, timeout=5):
            home_page.navigate_to_join_us()
            time.sleep(2)
            join_us_title = driver.title
            logger.info(f"Join Us page title: '{join_us_title}'")
        
        logger.info("✅ Page titles test completed")
    
    def test_url_verification(self, driver, logger):
        """
        Verify URLs contain expected patterns
        
        Demonstrates:
            - driver.current_url property
            - URL pattern matching
        """
        logger.info("### TEST: URL Verification ###")
        
        home_page = HomePage(driver)
        home_page.open()
        
        # Verify base URL
        current_url = driver.current_url
        assert "candymapper.com" in current_url.lower()
        logger.info(f"✓ Base URL verified: {current_url}")
        
        # Verify protocol
        assert current_url.startswith("https://") or current_url.startswith("http://")
        logger.info("✓ Protocol verified")
        
        logger.info("✅ URL verification test completed")

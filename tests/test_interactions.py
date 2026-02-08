"""
INTERACTION TESTS
Demonstrates: Actions class, keyboard actions, mouse actions, scroll operations
"""

import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from pages import HomePage


@pytest.mark.interaction
class TestInteractions:
    """
    Interaction test class
    
    Demonstrates:
        - Actions class
        - Hover interactions
        - Keyboard shortcuts
        - Mouse actions (double-click, right-click)
        - Scroll operations
        - Element highlighting
    """
    
    def test_hover_interactions(self, driver, logger):
        """
        Test hover interactions
        
        Demonstrates:
            - ActionChains
            - move_to_element
            - Hover effects
        """
        logger.info("### TEST: Hover Interactions ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        # Hover over navigation
        if home_page.is_displayed(home_page.NAV_MENU, timeout=5):
            home_page.hover_over_navigation()
            logger.info("✓ Hovered over navigation menu")
            time.sleep(1)
        
        # Hover over links
        links = driver.find_elements(By.TAG_NAME, "a")
        if links:
            actions = ActionChains(driver)
            for i, link in enumerate(links[:3]):  # Hover over first 3 links
                try:
                    actions.move_to_element(link).perform()
                    logger.info(f"✓ Hovered over link {i+1}: {link.text[:30]}")
                    time.sleep(0.3)
                except:
                    pass
        
        logger.info("✅ Hover interactions test completed")
    
    def test_keyboard_shortcuts(self, driver, logger):
        """
        Test keyboard shortcuts
        
        Demonstrates:
            - Keyboard actions
            - Key combinations (CTRL+A, CTRL+C, etc.)
            - Special keys (ESC, TAB, ENTER)
        """
        logger.info("### TEST: Keyboard Shortcuts ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        actions = ActionChains(driver)
        
        # CTRL+A (Select All)
        actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
        logger.info("✓ Sent CTRL+A")
        time.sleep(0.5)
        
        # ESC key
        actions.send_keys(Keys.ESCAPE).perform()
        logger.info("✓ Sent ESC")
        time.sleep(0.3)
        
        # TAB key
        actions.send_keys(Keys.TAB).perform()
        logger.info("✓ Sent TAB")
        time.sleep(0.3)
        
        # HOME key
        actions.send_keys(Keys.HOME).perform()
        logger.info("✓ Sent HOME")
        time.sleep(0.3)
        
        # END key
        actions.send_keys(Keys.END).perform()
        logger.info("✓ Sent END")
        time.sleep(0.3)
        
        # PAGE_DOWN
        actions.send_keys(Keys.PAGE_DOWN).perform()
        logger.info("✓ Sent PAGE_DOWN")
        time.sleep(0.3)
        
        # PAGE_UP
        actions.send_keys(Keys.PAGE_UP).perform()
        logger.info("✓ Sent PAGE_UP")
        time.sleep(0.3)
        
        logger.info("✅ Keyboard shortcuts test completed")
    
    def test_double_click(self, driver, logger):
        """
        Test double-click action
        
        Demonstrates:
            - double_click action
        """
        logger.info("### TEST: Double-Click ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        # Find an element to double-click
        headings = driver.find_elements(By.TAG_NAME, "h2")
        if headings:
            actions = ActionChains(driver)
            actions.double_click(headings[0]).perform()
            logger.info(f"✓ Double-clicked element: {headings[0].text[:30]}")
            time.sleep(0.5)
        
        logger.info("✅ Double-click test completed")
    
    def test_right_click(self, driver, logger):
        """
        Test right-click (context click)
        
        Demonstrates:
            - context_click action
            - Right-click menu
        """
        logger.info("### TEST: Right-Click ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        # Find an element to right-click
        headings = driver.find_elements(By.TAG_NAME, "h1")
        if headings:
            actions = ActionChains(driver)
            actions.context_click(headings[0]).perform()
            logger.info(f"✓ Right-clicked element: {headings[0].text[:30]}")
            time.sleep(1)
            
            # Close context menu with ESC
            actions.send_keys(Keys.ESCAPE).perform()
            logger.info("✓ Closed context menu")
        
        logger.info("✅ Right-click test completed")
    
    def test_scroll_operations(self, driver, logger):
        """
        Test various scroll operations
        
        Demonstrates:
            - JavaScript scroll
            - Scroll to element
            - Scroll to top/bottom
        """
        logger.info("### TEST: Scroll Operations ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        # Scroll to bottom
        home_page.scroll_to_bottom()
        logger.info("✓ Scrolled to bottom")
        time.sleep(1)
        
        # Scroll to top
        home_page.scroll_to_top()
        logger.info("✓ Scrolled to top")
        time.sleep(1)
        
        # Scroll to specific element
        if home_page.is_displayed(home_page.CONTACT_SECTION, timeout=5):
            home_page.scroll_to_contact_section()
            logger.info("✓ Scrolled to Contact section")
            time.sleep(1)
        
        if home_page.is_displayed(home_page.VITAL_SIGNS_SECTION, timeout=5):
            home_page.scroll_to_vital_signs()
            logger.info("✓ Scrolled to Vital Signs section")
            time.sleep(1)
        
        # Scroll using JavaScript with pixel values
        driver.execute_script("window.scrollTo(0, 500);")
        logger.info("✓ Scrolled to 500px")
        time.sleep(0.5)
        
        driver.execute_script("window.scrollBy(0, 200);")
        logger.info("✓ Scrolled by 200px")
        time.sleep(0.5)
        
        logger.info("✅ Scroll operations test completed")
    
    def test_element_highlighting(self, driver, logger):
        """
        Test element highlighting for debugging
        
        Demonstrates:
            - JavaScript style manipulation
            - Visual debugging technique
        """
        logger.info("### TEST: Element Highlighting ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        # Highlight page title
        if home_page.is_displayed(home_page.PAGE_TITLE, timeout=5):
            home_page.highlight_element(home_page.PAGE_TITLE)
            logger.info("✓ Highlighted page title")
            time.sleep(0.5)
        
        # Highlight navigation
        if home_page.is_displayed(home_page.NAV_MENU, timeout=5):
            home_page.highlight_element(home_page.NAV_MENU)
            logger.info("✓ Highlighted navigation menu")
            time.sleep(0.5)
        
        logger.info("✅ Element highlighting test completed")
    
    def test_chained_actions(self, driver, logger):
        """
        Test chained actions
        
        Demonstrates:
            - Chaining multiple actions
            - Complex interaction sequences
        """
        logger.info("### TEST: Chained Actions ###")
        
        home_page = HomePage(driver)
        home_page.open()
        home_page.close_popup()
        
        actions = ActionChains(driver)
        
        # Find elements for chained actions
        if home_page.is_displayed(home_page.NAV_MENU, timeout=5):
            nav = driver.find_element(*home_page.NAV_MENU)
            
            # Chain: move to element, pause, send key
            actions.move_to_element(nav).pause(0.5).send_keys(Keys.TAB).perform()
            logger.info("✓ Executed chained actions: hover + pause + tab")
            time.sleep(0.5)
        
        # Chain: multiple key presses
        actions.send_keys(Keys.HOME).pause(0.3).send_keys(Keys.END).perform()
        logger.info("✓ Executed chained keys: HOME + END")
        
        logger.info("✅ Chained actions test completed")

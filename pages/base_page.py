"""
Base Page Module
Provides common methods for all page objects
Demonstrates: ALL core Selenium interactions and advanced techniques
"""

import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    NoSuchElementException,
    ElementClickInterceptedException
)
from utils.logger import get_logger


class BasePage:
    """
    Base page class with common methods for all page objects
    
    Demonstrates:
        - Explicit waits with all expected conditions
        - Custom wait conditions
        - JavaScript executor usage
        - Actions class for complex interactions
        - Stale element handling
        - Screenshot capture
        - Element state verification
        - Scroll operations
    """
    
    def __init__(self, driver):
        """
        Initialize base page
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = get_logger(__name__)
        self.actions = ActionChains(driver)
    
    # ==================== ELEMENT FINDING ====================
    
    def find_element(self, locator, timeout=10):
        """
        Find element with explicit wait
        
        Args:
            locator (tuple): Locator tuple (By.TYPE, "value")
            timeout (int): Wait timeout in seconds
            
        Returns:
            WebElement: Found element
            
        Demonstrates:
            - Explicit wait
            - Expected condition: presence_of_element_located
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(EC.presence_of_element_located(locator))
            self.logger.info(f"Found element: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Element not found: {locator}")
            raise
    
    def find_elements(self, locator, timeout=10):
        """
        Find multiple elements with explicit wait
        
        Args:
            locator (tuple): Locator tuple
            timeout (int): Wait timeout
            
        Returns:
            list: List of WebElements
            
        Demonstrates:
            - Finding multiple elements
            - Expected condition: presence_of_all_elements_located
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            elements = wait.until(EC.presence_of_all_elements_located(locator))
            self.logger.info(f"Found {len(elements)} elements: {locator}")
            return elements
        except TimeoutException:
            self.logger.error(f"Elements not found: {locator}")
            return []
    
    def wait_for_element_visible(self, locator, timeout=10):
        """
        Wait for element to be visible
        
        Demonstrates:
            - Expected condition: visibility_of_element_located
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_element_clickable(self, locator, timeout=10):
        """
        Wait for element to be clickable
        
        Demonstrates:
            - Expected condition: element_to_be_clickable
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_element_invisible(self, locator, timeout=10):
        """
        Wait for element to become invisible
        
        Demonstrates:
            - Expected condition: invisibility_of_element_located
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))
    
    # ==================== ELEMENT INTERACTIONS ====================
    
    def click(self, locator, timeout=10):
        """
        Click element with wait for clickability
        
        Demonstrates:
            - Click action
            - Wait for clickable
            - Stale element retry logic
        """
        retries = 3
        for attempt in range(retries):
            try:
                element = self.wait_for_element_clickable(locator, timeout)
                element.click()
                self.logger.info(f"Clicked element: {locator}")
                return
            except StaleElementReferenceException:
                if attempt == retries - 1:
                    raise
                self.logger.warning(f"Stale element, retrying... ({attempt + 1}/{retries})")
                time.sleep(0.5)
            except ElementClickInterceptedException:
                self.logger.warning("Click intercepted, trying JavaScript click")
                self.js_click(locator)
                return
    
    def enter_text(self, locator, text, timeout=10, clear_first=True):
        """
        Enter text into input field
        
        Args:
            locator (tuple): Element locator
            text (str): Text to enter
            timeout (int): Wait timeout
            clear_first (bool): Clear field before entering text
            
        Demonstrates:
            - send_keys method
            - clear method
            - Text input
        """
        element = self.find_element(locator, timeout)
        if clear_first:
            element.clear()
        element.send_keys(text)
        self.logger.info(f"Entered text '{text}' into element: {locator}")
    
    def get_text(self, locator, timeout=10):
        """
        Get text from element
        
        Demonstrates:
            - text property
            - Text retrieval
        """
        element = self.find_element(locator, timeout)
        text = element.text
        self.logger.info(f"Got text '{text}' from element: {locator}")
        return text
    
    def get_attribute(self, locator, attribute_name, timeout=10):
        """
        Get attribute value from element
        
        Demonstrates:
            - get_attribute method
            - Attribute access
        """
        element = self.find_element(locator, timeout)
        value = element.get_attribute(attribute_name)
        self.logger.info(f"Got attribute '{attribute_name}' = '{value}' from element: {locator}")
        return value
    
    # ==================== ELEMENT STATE CHECKS ====================
    
    def is_displayed(self, locator, timeout=5):
        """
        Check if element is displayed
        
        Demonstrates:
            - is_displayed method
            - Element visibility check
        """
        try:
            element = self.find_element(locator, timeout)
            return element.is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False
    
    def is_enabled(self, locator, timeout=5):
        """
        Check if element is enabled
        
        Demonstrates:
            - is_enabled method
            - Element state check
        """
        try:
            element = self.find_element(locator, timeout)
            return element.is_enabled()
        except (TimeoutException, NoSuchElementException):
            return False
    
    def is_selected(self, locator, timeout=5):
        """
        Check if element is selected (for checkboxes/radio buttons)
        
        Demonstrates:
            - is_selected method
            - Checkbox/radio state check
        """
        try:
            element = self.find_element(locator, timeout)
            return element.is_selected()
        except (TimeoutException, NoSuchElementException):
            return False
    
    # ==================== JAVASCRIPT EXECUTOR ====================
    
    def execute_script(self, script, *args):
        """
        Execute JavaScript
        
        Demonstrates:
            - execute_script method
            - JavaScript execution
        """
        return self.driver.execute_script(script, *args)
    
    def js_click(self, locator, timeout=10):
        """
        Click element using JavaScript
        
        Demonstrates:
            - JavaScript click (bypasses overlays)
            - Alternative click method
        """
        element = self.find_element(locator, timeout)
        self.driver.execute_script("arguments[0].click();", element)
        self.logger.info(f"JavaScript clicked element: {locator}")
    
    def scroll_to_element(self, locator, timeout=10):
        """
        Scroll to element using JavaScript
        
        Demonstrates:
            - scrollIntoView JavaScript method
            - Scroll operations
        """
        element = self.find_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.logger.info(f"Scrolled to element: {locator}")
        time.sleep(0.3)  # Small delay for smooth scrolling
    
    def scroll_to_bottom(self):
        """
        Scroll to bottom of page
        
        Demonstrates:
            - Page scroll using JavaScript
        """
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self.logger.info("Scrolled to bottom of page")
    
    def scroll_to_top(self):
        """
        Scroll to top of page
        
        Demonstrates:
            - Page scroll to top
        """
        self.driver.execute_script("window.scrollTo(0, 0);")
        self.logger.info("Scrolled to top of page")
    
    def highlight_element(self, locator, timeout=10):
        """
        Highlight element with red border (for debugging)
        
        Demonstrates:
            - JavaScript style manipulation
            - Visual debugging
        """
        element = self.find_element(locator, timeout)
        original_style = element.get_attribute('style')
        self.driver.execute_script(
            "arguments[0].setAttribute('style', 'border: 3px solid red;');",
            element
        )
        time.sleep(0.5)
        self.driver.execute_script(
            f"arguments[0].setAttribute('style', '{original_style}');",
            element
        )
    
    # ==================== ACTIONS CLASS ====================
    
    def hover(self, locator, timeout=10):
        """
        Hover over element
        
        Demonstrates:
            - ActionChains
            - move_to_element
            - Mouse hover
        """
        element = self.find_element(locator, timeout)
        self.actions.move_to_element(element).perform()
        self.logger.info(f"Hovered over element: {locator}")
    
    def double_click(self, locator, timeout=10):
        """
        Double-click element
        
        Demonstrates:
            - double_click action
        """
        element = self.find_element(locator, timeout)
        self.actions.double_click(element).perform()
        self.logger.info(f"Double-clicked element: {locator}")
    
    def right_click(self, locator, timeout=10):
        """
        Right-click element (context click)
        
        Demonstrates:
            - context_click action
            - Right-click menu
        """
        element = self.find_element(locator, timeout)
        self.actions.context_click(element).perform()
        self.logger.info(f"Right-clicked element: {locator}")
    
    def drag_and_drop(self, source_locator, target_locator, timeout=10):
        """
        Drag and drop element
        
        Demonstrates:
            - drag_and_drop action
            - Complex mouse interactions
        """
        source = self.find_element(source_locator, timeout)
        target = self.find_element(target_locator, timeout)
        self.actions.drag_and_drop(source, target).perform()
        self.logger.info(f"Dragged {source_locator} to {target_locator}")
    
    def send_keys_with_actions(self, keys):
        """
        Send keyboard keys using Actions
        
        Demonstrates:
            - Keyboard actions
            - Key combinations
        """
        self.actions.send_keys(keys).perform()
        self.logger.info(f"Sent keys: {keys}")
    
    def key_combination(self, *keys):
        """
        Send key combination (e.g., CTRL+A)
        
        Demonstrates:
            - key_down and key_up
            - Keyboard shortcuts
        """
        for key in keys[:-1]:
            self.actions.key_down(key)
        self.actions.send_keys(keys[-1])
        for key in reversed(keys[:-1]):
            self.actions.key_up(key)
        self.actions.perform()
        self.logger.info(f"Sent key combination: {keys}")
    
    # ==================== WAIT UTILITIES ====================
    
    def wait_for_text_in_element(self, locator, text, timeout=10):
        """
        Wait for specific text in element
        
        Demonstrates:
            - Expected condition: text_to_be_present_in_element
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.text_to_be_present_in_element(locator, text))
    
    def wait_for_url_contains(self, url_part, timeout=10):
        """
        Wait for URL to contain specific text
        
        Demonstrates:
            - Expected condition: url_contains
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.url_contains(url_part))
    
    def wait_for_title_contains(self, title_part, timeout=10):
        """
        Wait for page title to contain specific text
        
        Demonstrates:
            - Expected condition: title_contains
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.title_contains(title_part))
    
    # ==================== FRAME & WINDOW HANDLING ====================
    
    def switch_to_frame(self, frame_locator=None, frame_index=None, frame_name=None):
        """
        Switch to iframe
        
        Demonstrates:
            - Frame switching
            - Multiple frame switch methods
        """
        if frame_locator:
            frame = self.find_element(frame_locator)
            self.driver.switch_to.frame(frame)
            self.logger.info(f"Switched to frame: {frame_locator}")
        elif frame_index is not None:
            self.driver.switch_to.frame(frame_index)
            self.logger.info(f"Switched to frame index: {frame_index}")
        elif frame_name:
            self.driver.switch_to.frame(frame_name)
            self.logger.info(f"Switched to frame name: {frame_name}")
    
    def switch_to_default_content(self):
        """
        Switch back to main content from iframe
        
        Demonstrates:
            - switch_to.default_content
        """
        self.driver.switch_to.default_content()
        self.logger.info("Switched to default content")
    
    def switch_to_parent_frame(self):
        """
        Switch to parent frame
        
        Demonstrates:
            - switch_to.parent_frame
        """
        self.driver.switch_to.parent_frame()
        self.logger.info("Switched to parent frame")
    
    def get_window_handles(self):
        """
        Get all window handles
        
        Demonstrates:
            - window_handles property
        """
        return self.driver.window_handles
    
    def switch_to_window(self, window_handle):
        """
        Switch to specific window
        
        Demonstrates:
            - switch_to.window
        """
        self.driver.switch_to.window(window_handle)
        self.logger.info(f"Switched to window: {window_handle}")
    
    def switch_to_new_window(self):
        """
        Switch to newly opened window
        
        Demonstrates:
            - Multiple window handling
            - Window switching logic
        """
        original_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles
        
        for window in all_windows:
            if window != original_window:
                self.driver.switch_to.window(window)
                self.logger.info("Switched to new window")
                return
    
    # ==================== ALERT HANDLING ====================
    
    def accept_alert(self, timeout=10):
        """
        Accept alert
        
        Demonstrates:
            - Alert handling
            - switch_to.alert
            - accept method
        """
        wait = WebDriverWait(self.driver, timeout)
        alert = wait.until(EC.alert_is_present())
        alert.accept()
        self.logger.info("Accepted alert")
    
    def dismiss_alert(self, timeout=10):
        """
        Dismiss alert
        
        Demonstrates:
            - dismiss method
        """
        wait = WebDriverWait(self.driver, timeout)
        alert = wait.until(EC.alert_is_present())
        alert.dismiss()
        self.logger.info("Dismissed alert")
    
    def get_alert_text(self, timeout=10):
        """
        Get alert text
        
        Demonstrates:
            - Alert text retrieval
        """
        wait = WebDriverWait(self.driver, timeout)
        alert = wait.until(EC.alert_is_present())
        text = alert.text
        self.logger.info(f"Alert text: {text}")
        return text
    
    def send_text_to_alert(self, text, timeout=10):
        """
        Send text to alert prompt
        
        Demonstrates:
            - Alert send_keys
            - Prompt handling
        """
        wait = WebDriverWait(self.driver, timeout)
        alert = wait.until(EC.alert_is_present())
        alert.send_keys(text)
        alert.accept()
        self.logger.info(f"Sent text to alert: {text}")
    
    # ==================== SCREENSHOT ====================
    
    def take_screenshot(self, name):
        """
        Take screenshot
        
        Demonstrates:
            - Screenshot capture
        """
        from utils.helpers import save_screenshot
        filepath = save_screenshot(self.driver, name)
        self.logger.info(f"Screenshot saved: {filepath}")
        return filepath
    
    # ==================== NAVIGATION ====================
    
    def navigate_to(self, url):
        """Navigate to URL"""
        self.driver.get(url)
        self.logger.info(f"Navigated to: {url}")
    
    def refresh_page(self):
        """Refresh current page"""
        self.driver.refresh()
        self.logger.info("Page refreshed")
    
    def go_back(self):
        """Go back in browser history"""
        self.driver.back()
        self.logger.info("Navigated back")
    
    def go_forward(self):
        """Go forward in browser history"""
        self.driver.forward()
        self.logger.info("Navigated forward")
    
    def get_current_url(self):
        """Get current URL"""
        return self.driver.current_url
    
    def get_page_title(self):
        """Get page title"""
        return self.driver.title

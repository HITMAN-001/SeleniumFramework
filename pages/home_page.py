"""
Home Page Object
Represents the CandyMapper home page
Demonstrates: XPath axes, XPath functions, CSS selectors, popup handling
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    """
    Home page object for candymapper.com
    
    Demonstrates:
        - Multiple locator strategies
        - XPath with axes (parent, child, following-sibling, etc.)
        - XPath functions (contains, starts-with, normalize-space, text)
        - CSS selectors with various combinations
        - Popup/modal handling
    """
    
    # ==================== LOCATORS ====================
    
    # Popup locators - demonstrating various strategies
    POPUP_MODAL = (By.XPATH, "//div[contains(@class, 'popup') or contains(@class, 'modal')]")
    POPUP_CLOSE_BUTTON = (By.XPATH, "//button[contains(text(), '×') or contains(@class, 'close')]")
    
    # Navigation menu - demonstrating XPath axes
    NAV_MENU = (By.CSS_SELECTOR, "nav")
    HOME_LINK = (By.LINK_TEXT, "Home")
    JOIN_US_LINK = (By.LINK_TEXT, "JOIN US")
    FIND_CANDY_LINK = (By.LINK_TEXT, "FIND MY CANDY!")
    HALLOWEEN_PARTY_LINK = (By.LINK_TEXT, "Halloween Party")
    
    # Header elements - demonstrating CSS selectors
    PAGE_TITLE = (By.CSS_SELECTOR, "h1")
    SITE_LOGO = (By.CSS_SELECTOR, "img[src*='logo']")
    
    # Content sections - demonstrating XPath functions
    VITAL_SIGNS_SECTION = (By.XPATH, "//h2[contains(text(), 'Vital Signs')]")
    CONTACT_SECTION = (By.XPATH, "//h2[normalize-space(text())='Contact Us']")
    SITE_CONTENT_SECTION = (By.XPATH, "//h2[text()='Site Content']")
    
    # XPath axes demonstrations
    # Parent axis - find parent of an element
    BUTTON_PARENT = (By.XPATH, "//button[@class='submit']/parent::form")
    
    # Child axis - find direct children
    NAV_CHILDREN = (By.XPATH, "//nav/child::a")
    
    # Following-sibling - elements after current
    HEADING_NEXT_SIBLING = (By.XPATH, "//h2[text()='Contact Us']/following-sibling::div[1]")
    
    # Preceding-sibling - elements before current
    ELEMENT_PREV_SIBLING = (By.XPATH, "//div[@class='footer']/preceding-sibling::div[1]")
    
    # Ancestor - find ancestor elements
    INPUT_ANCESTOR_FORM = (By.XPATH, "//input[@type='text']/ancestor::form")
    
    # Descendant - find all descendants
    FORM_ALL_INPUTS = (By.XPATH, "//form/descendant::input")
    
    # XPath functions demonstrations
    # contains() - partial match
    ALERT_ELEMENTS = (By.XPATH, "//div[contains(@class, 'alert')]")
    ERROR_MESSAGES = (By.XPATH, "//span[contains(@class, 'error') or contains(@class, 'warning')]")
    
    # starts-with() - prefix match
    DYNAMIC_IDS = (By.XPATH, "//div[starts-with(@id, 'dynamic_')]")
    
    # normalize-space() - handle whitespace
    EXACT_TEXT_MATCH = (By.XPATH, "//button[normalize-space(text())='Submit']")
    
    # text() - exact text match
    EXACT_HEADING = (By.XPATH, "//h3[text()='Services']")
    
    # Multiple conditions with and/or
    REQUIRED_TEXT_INPUT = (By.XPATH, "//input[@type='text' and @required]")
    SUBMIT_OR_BUTTON = (By.XPATH, "//button[@type='submit' or @class='btn-submit']")
    
    # CSS selector demonstrations
    # Attribute selectors
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    EXTERNAL_LINKS = (By.CSS_SELECTOR, "a[href^='http']")
    PDF_LINKS = (By.CSS_SELECTOR, "a[href$='.pdf']")
    LOGIN_RELATED = (By.CSS_SELECTOR, "a[href*='login']")
    
    # Pseudo-classes
    FIRST_LIST_ITEM = (By.CSS_SELECTOR, "ul li:first-child")
    LAST_LIST_ITEM = (By.CSS_SELECTOR, "ul li:last-child")
    THIRD_ITEM = (By.CSS_SELECTOR, "ul li:nth-child(3)")
    
    # Combinators
    DIRECT_CHILD_P = (By.CSS_SELECTOR, "div > p")
    DESCENDANT_SPAN = (By.CSS_SELECTOR, "div span")
    ADJACENT_SIBLING = (By.CSS_SELECTOR, "h2 + p")
    GENERAL_SIBLING = (By.CSS_SELECTOR, "h2 ~ div")
    
    # Footer
    FOOTER = (By.CSS_SELECTOR, "footer")
    COPYRIGHT_TEXT = (By.XPATH, "//footer//text()[contains(., 'Copyright')]")
    
    def __init__(self, driver):
        """Initialize home page"""
        super().__init__(driver)
        self.url = "https://candymapper.com/"
    
    # ==================== PAGE ACTIONS ====================
    
    def open(self):
        """
        Open home page
        
        Demonstrates:
            - Navigation
        """
        self.navigate_to(self.url)
        self.logger.info("Opened CandyMapper home page")
    
    def close_popup(self, timeout=10):
        """
        Close popup modal if present
        
        Demonstrates:
            - Popup handling
            - Element visibility check
            - Click action
        """
        try:
            if self.is_displayed(self.POPUP_MODAL, timeout=timeout):
                self.logger.info("Popup detected, attempting to close")
                self.click(self.POPUP_CLOSE_BUTTON, timeout=timeout)
                self.wait_for_element_invisible(self.POPUP_MODAL, timeout=5)
                self.logger.info("Popup closed successfully")
                return True
        except Exception as e:
            self.logger.warning(f"No popup found or error closing: {e}")
        return False
    
    def get_page_heading(self):
        """
        Get main page heading
        
        Demonstrates:
            - Text retrieval
        """
        return self.get_text(self.PAGE_TITLE)
    
    def navigate_to_join_us(self):
        """
        Navigate to Join Us page
        
        Demonstrates:
            - Link clicking
            - Navigation
        """
        self.click(self.JOIN_US_LINK)
        self.logger.info("Navigated to Join Us page")
    
    def navigate_to_find_candy(self):
        """Navigate to Find My Candy page"""
        self.click(self.FIND_CANDY_LINK)
        self.logger.info("Navigated to Find My Candy page")
    
    def navigate_to_halloween_party(self):
        """Navigate to Halloween Party page"""
        self.click(self.HALLOWEEN_PARTY_LINK)
        self.logger.info("Navigated to Halloween Party page")
    
    def scroll_to_contact_section(self):
        """
        Scroll to contact section
        
        Demonstrates:
            - Scroll to element
        """
        self.scroll_to_element(self.CONTACT_SECTION)
    
    def scroll_to_vital_signs(self):
        """Scroll to vital signs section"""
        self.scroll_to_element(self.VITAL_SIGNS_SECTION)
    
    def get_all_navigation_links(self):
        """
        Get all navigation links
        
        Demonstrates:
            - Finding multiple elements
            - List comprehension with elements
        """
        links = self.find_elements(self.NAV_CHILDREN)
        return [link.text for link in links if link.text]
    
    def hover_over_navigation(self):
        """
        Hover over navigation menu
        
        Demonstrates:
            - Hover action
        """
        self.hover(self.NAV_MENU)
    
    def verify_page_loaded(self):
        """
        Verify page loaded successfully
        
        Demonstrates:
            - Multiple element checks
            - Page verification
        """
        assert self.is_displayed(self.PAGE_TITLE), "Page title not displayed"
        assert "CandyMapper" in self.get_page_title(), "Page title incorrect"
        self.logger.info("Home page loaded successfully")
        return True

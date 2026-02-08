"""
Contact Page Object
Represents contact form functionality
Demonstrates: Form handling, iframe switching, input interactions
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactPage(BasePage):
    """
    Contact page/section object
    
    Demonstrates:
        - Form field interactions
        - iFrame handling (reCAPTCHA)
        - Input validation
        - Form submission
    """
    
    # ==================== LOCATORS ====================
    
    # Form fields
    NAME_INPUT = (By.CSS_SELECTOR, "input[name='name'], input[placeholder*='Name']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PHONE_INPUT = (By.CSS_SELECTOR, "input[type='tel'], input[name='phone']")
    MESSAGE_TEXTAREA = (By.CSS_SELECTOR, "textarea[name='message'], textarea[placeholder*='Message']")
    
    # Submit button
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' or contains(text(), 'Submit') or contains(text(), 'Send')]")
    
    # reCAPTCHA iframe
    RECAPTCHA_IFRAME = (By.CSS_SELECTOR, "iframe[src*='recaptcha']")
    RECAPTCHA_CHECKBOX = (By.CSS_SELECTOR, ".recaptcha-checkbox")
    
    # Success/Error messages
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(text(), 'success')]")
    ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'alert')]")
    
    # Contact section heading
    CONTACT_HEADING = (By.XPATH, "//h2[contains(text(), 'Contact')]")
    
    def __init__(self, driver):
        """Initialize contact page"""
        super().__init__(driver)
    
    # ==================== PAGE ACTIONS ====================
    
    def fill_contact_form(self, name, email, phone=None, message=None):
        """
        Fill contact form
        
        Args:
            name (str): Name to enter
            email (str): Email to enter
            phone (str): Phone number (optional)
            message (str): Message text (optional)
            
        Demonstrates:
            - Multiple input field interactions
            - Optional field handling
            - Form filling
        """
        self.logger.info(f"Filling contact form for: {name}")
        
        # Scroll to contact section
        if self.is_displayed(self.CONTACT_HEADING, timeout=5):
            self.scroll_to_element(self.CONTACT_HEADING)
        
        # Fill name
        if self.is_displayed(self.NAME_INPUT, timeout=5):
            self.enter_text(self.NAME_INPUT, name)
        
        # Fill email
        if self.is_displayed(self.EMAIL_INPUT, timeout=5):
            self.enter_text(self.EMAIL_INPUT, email)
        
        # Fill phone if provided and field exists
        if phone and self.is_displayed(self.PHONE_INPUT, timeout=3):
            self.enter_text(self.PHONE_INPUT, phone)
        
        # Fill message if provided and field exists
        if message and self.is_displayed(self.MESSAGE_TEXTAREA, timeout=3):
            self.enter_text(self.MESSAGE_TEXTAREA, message)
        
        self.logger.info("Contact form filled successfully")
    
    def handle_recaptcha(self):
        """
        Handle reCAPTCHA (switch to iframe and back)
        
        Demonstrates:
            - iFrame detection
            - Switch to frame
            - Switch back to default content
            - Frame handling
            
        Note: Actual reCAPTCHA solving is not automated (against ToS)
        This demonstrates the frame switching technique
        """
        try:
            if self.is_displayed(self.RECAPTCHA_IFRAME, timeout=5):
                self.logger.info("reCAPTCHA iframe detected")
                
                # Switch to reCAPTCHA iframe
                self.switch_to_frame(frame_locator=self.RECAPTCHA_IFRAME)
                self.logger.info("Switched to reCAPTCHA iframe")
                
                # In real scenario, you would interact with reCAPTCHA here
                # For demo purposes, we just verify we can access it
                if self.is_displayed(self.RECAPTCHA_CHECKBOX, timeout=3):
                    self.logger.info("reCAPTCHA checkbox found")
                
                # Switch back to main content
                self.switch_to_default_content()
                self.logger.info("Switched back to main content")
                return True
        except Exception as e:
            self.logger.warning(f"reCAPTCHA handling failed: {e}")
            self.switch_to_default_content()  # Ensure we're back to main content
        return False
    
    def submit_form(self):
        """
        Submit contact form
        
        Demonstrates:
            - Button click
            - Form submission
        """
        if self.is_displayed(self.SUBMIT_BUTTON, timeout=5):
            self.click(self.SUBMIT_BUTTON)
            self.logger.info("Contact form submitted")
        else:
            self.logger.warning("Submit button not found")
    
    def get_success_message(self):
        """
        Get success message text
        
        Demonstrates:
            - Message retrieval
            - Success verification
        """
        if self.is_displayed(self.SUCCESS_MESSAGE, timeout=10):
            return self.get_text(self.SUCCESS_MESSAGE)
        return None
    
    def get_error_message(self):
        """
        Get error message text
        
        Demonstrates:
            - Error message retrieval
        """
        if self.is_displayed(self.ERROR_MESSAGE, timeout=5):
            return self.get_text(self.ERROR_MESSAGE)
        return None
    
    def is_form_displayed(self):
        """
        Check if contact form is displayed
        
        Demonstrates:
            - Form visibility check
        """
        return (self.is_displayed(self.NAME_INPUT, timeout=5) or 
                self.is_displayed(self.EMAIL_INPUT, timeout=5))

"""
Downloads Page Object
Represents downloads functionality
Demonstrates: File downloads, link handling, window management
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.helpers import wait_for_file_download, get_download_path
import os


class DownloadsPage(BasePage):
    """
    Downloads page object
    
    Demonstrates:
        - File download handling
        - Link clicking
        - File verification
        - Multiple window handling
    """
    
    # ==================== LOCATORS ====================
    
    # Download links - using multiple strategies
    VAMPIRE_DOWNLOAD_LINK = (By.XPATH, "//a[contains(text(), 'Vampire') and contains(@href, '.jpg')]")
    ZOMBIE_DOWNLOAD_LINK = (By.XPATH, "//a[contains(text(), 'Zombie') and contains(@href, '.PNG')]")
    
    # Alternative locators using partial link text
    VAMPIRE_LINK_ALT = (By.PARTIAL_LINK_TEXT, "Vampire")
    ZOMBIE_LINK_ALT = (By.PARTIAL_LINK_TEXT, "Zombie")
    
    # Downloads section
    DOWNLOADS_HEADING = (By.XPATH, "//h2[contains(text(), 'Downloads')]")
    
    # All download links
    ALL_DOWNLOAD_LINKS = (By.CSS_SELECTOR, "a[href*='download'], a[download]")
    
    def __init__(self, driver):
        """Initialize downloads page"""
        super().__init__(driver)
        self.download_dir = get_download_path()
    
    # ==================== PAGE ACTIONS ====================
    
    def scroll_to_downloads_section(self):
        """
        Scroll to downloads section
        
        Demonstrates:
            - Scroll to element
        """
        if self.is_displayed(self.DOWNLOADS_HEADING, timeout=10):
            self.scroll_to_element(self.DOWNLOADS_HEADING)
            self.logger.info("Scrolled to downloads section")
    
    def download_vampire_image(self):
        """
        Download vampire image
        
        Demonstrates:
            - File download
            - Link clicking
            - Download verification
        """
        self.logger.info("Attempting to download vampire image")
        
        try:
            # Scroll to downloads section first
            self.scroll_to_downloads_section()
            
            # Click download link
            if self.is_displayed(self.VAMPIRE_DOWNLOAD_LINK, timeout=5):
                self.click(self.VAMPIRE_DOWNLOAD_LINK)
            elif self.is_displayed(self.VAMPIRE_LINK_ALT, timeout=5):
                self.click(self.VAMPIRE_LINK_ALT)
            else:
                self.logger.warning("Vampire download link not found")
                return False
            
            # Wait for download to complete
            downloaded = wait_for_file_download(self.download_dir, "vampire.jpg", timeout=30)
            
            if downloaded:
                self.logger.info("Vampire image downloaded successfully")
                return True
            else:
                self.logger.warning("Vampire image download timeout")
                return False
                
        except Exception as e:
            self.logger.error(f"Error downloading vampire image: {e}")
            return False
    
    def download_zombie_image(self):
        """
        Download zombie image
        
        Demonstrates:
            - File download
            - Case-sensitive filename handling
        """
        self.logger.info("Attempting to download zombie image")
        
        try:
            # Scroll to downloads section
            self.scroll_to_downloads_section()
            
            # Click download link
            if self.is_displayed(self.ZOMBIE_DOWNLOAD_LINK, timeout=5):
                self.click(self.ZOMBIE_DOWNLOAD_LINK)
            elif self.is_displayed(self.ZOMBIE_LINK_ALT, timeout=5):
                self.click(self.ZOMBIE_LINK_ALT)
            else:
                self.logger.warning("Zombie download link not found")
                return False
            
            # Wait for download (note: filename is case-sensitive)
            downloaded = wait_for_file_download(self.download_dir, "Zombie.PNG", timeout=30)
            
            if downloaded:
                self.logger.info("Zombie image downloaded successfully")
                return True
            else:
                self.logger.warning("Zombie image download timeout")
                return False
                
        except Exception as e:
            self.logger.error(f"Error downloading zombie image: {e}")
            return False
    
    def verify_file_downloaded(self, filename):
        """
        Verify file was downloaded
        
        Args:
            filename (str): Filename to check
            
        Returns:
            bool: True if file exists
            
        Demonstrates:
            - File system verification
        """
        filepath = os.path.join(self.download_dir, filename)
        exists = os.path.exists(filepath)
        
        if exists:
            file_size = os.path.getsize(filepath)
            self.logger.info(f"File '{filename}' found ({file_size} bytes)")
        else:
            self.logger.warning(f"File '{filename}' not found")
        
        return exists
    
    def get_all_download_links(self):
        """
        Get all download links on page
        
        Demonstrates:
            - Finding multiple elements
            - Attribute extraction
        """
        links = self.find_elements(self.ALL_DOWNLOAD_LINKS)
        download_info = []
        
        for link in links:
            try:
                text = link.text
                href = link.get_attribute('href')
                if text and href:
                    download_info.append({'text': text, 'href': href})
            except:
                continue
        
        self.logger.info(f"Found {len(download_info)} download links")
        return download_info
    
    def click_external_link_new_tab(self, link_locator):
        """
        Click link that opens in new tab
        
        Demonstrates:
            - New window/tab handling
            - Window switching
        """
        original_window = self.driver.current_window_handle
        original_windows = self.get_window_handles()
        
        # Click link
        self.click(link_locator)
        
        # Wait for new window
        import time
        time.sleep(2)
        
        new_windows = self.get_window_handles()
        
        # Find and switch to new window
        for window in new_windows:
            if window not in original_windows:
                self.switch_to_window(window)
                self.logger.info("Switched to new tab")
                return window
        
        return None

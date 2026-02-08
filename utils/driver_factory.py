"""
Driver Factory Module
Provides WebDriver instances with various configurations
Demonstrates: Browser options, download settings, window management
"""

import os
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


class DriverFactory:
    """Factory class for creating WebDriver instances"""
    
    @staticmethod
    def load_config():
        """Load configuration from config.json"""
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.json')
        with open(config_path, 'r') as f:
            return json.load(f)
    
    @staticmethod
    def get_driver(browser=None, headless=None):
        """
        Create and return a WebDriver instance
        
        Args:
            browser (str): Browser name ('chrome' or 'firefox')
            headless (bool): Run in headless mode
            
        Returns:
            WebDriver: Configured WebDriver instance
            
        Demonstrates:
            - Browser options configuration
            - Download directory setup
            - Window size management
            - Headless mode
            - WebDriver manager for automatic driver installation
        """
        config = DriverFactory.load_config()
        
        # Use config values if not provided
        browser = browser or config.get('browser', 'chrome')
        headless = headless if headless is not None else config.get('headless', False)
        
        # Get absolute download directory path
        download_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), '..', config.get('download_directory', 'downloads'))
        )
        
        if browser.lower() == 'chrome':
            return DriverFactory._create_chrome_driver(headless, download_dir, config)
        elif browser.lower() == 'firefox':
            return DriverFactory._create_firefox_driver(headless, download_dir, config)
        else:
            raise ValueError(f"Unsupported browser: {browser}")
    
    @staticmethod
    def _create_chrome_driver(headless, download_dir, config):
        """
        Create Chrome WebDriver with custom options
        
        Demonstrates:
            - Chrome options configuration
            - Download preferences
            - Performance optimization
            - Security settings
        """
        options = ChromeOptions()
        
        # Headless mode
        if headless:
            options.add_argument('--headless=new')
        
        # Performance and stability options
        options.add_argument('--disable-gpu')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        
        # Window size
        width = config.get('window_size', {}).get('width', 1920)
        height = config.get('window_size', {}).get('height', 1080)
        options.add_argument(f'--window-size={width},{height}')
        
        # Download preferences
        prefs = {
            "download.default_directory": download_dir,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True,
            "profile.default_content_settings.popups": 0,
        }
        options.add_experimental_option("prefs", prefs)
        
        # Exclude automation flags
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Create driver with automatic driver management
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        # Set timeouts
        driver.set_page_load_timeout(config.get('page_load_timeout', 30))
        
        return driver
    
    @staticmethod
    def _create_firefox_driver(headless, download_dir, config):
        """
        Create Firefox WebDriver with custom options
        
        Demonstrates:
            - Firefox options configuration
            - Download preferences
            - Profile settings
        """
        options = FirefoxOptions()
        
        # Headless mode
        if headless:
            options.add_argument('--headless')
        
        # Download preferences
        options.set_preference("browser.download.folderList", 2)
        options.set_preference("browser.download.dir", download_dir)
        options.set_preference("browser.download.useDownloadDir", True)
        options.set_preference("browser.helperApps.neverAsk.saveToDisk", 
                             "image/jpeg,image/png,application/pdf")
        
        # Create driver with automatic driver management
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        
        # Set window size
        width = config.get('window_size', {}).get('width', 1920)
        height = config.get('window_size', {}).get('height', 1080)
        driver.set_window_size(width, height)
        
        # Set timeouts
        driver.set_page_load_timeout(config.get('page_load_timeout', 30))
        
        return driver

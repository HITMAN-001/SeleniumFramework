"""
Helper Utilities Module
Provides common helper functions for test automation
Demonstrates: File operations, data loading, screenshot utilities
"""

import os
import json
import time
from datetime import datetime


def load_test_data(filename='test_data.json'):
    """
    Load test data from JSON file
    
    Args:
        filename (str): Test data filename
        
    Returns:
        dict: Test data
        
    Demonstrates:
        - File I/O operations
        - JSON parsing
        - Path handling
    """
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', filename)
    with open(data_path, 'r') as f:
        return json.load(f)


def save_screenshot(driver, name, directory='screenshots'):
    """
    Save screenshot with timestamp
    
    Args:
        driver: WebDriver instance
        name (str): Screenshot name
        directory (str): Directory to save screenshot
        
    Returns:
        str: Screenshot file path
        
    Demonstrates:
        - Screenshot capture
        - File naming with timestamps
        - Directory creation
    """
    # Create screenshots directory if it doesn't exist
    screenshot_dir = os.path.join(os.path.dirname(__file__), '..', directory)
    if not os.path.exists(screenshot_dir):
        os.makedirs(screenshot_dir)
    
    # Create timestamped filename
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{name}_{timestamp}.png"
    filepath = os.path.join(screenshot_dir, filename)
    
    # Save screenshot
    driver.save_screenshot(filepath)
    return filepath


def wait_for_file_download(download_dir, filename, timeout=30):
    """
    Wait for file to be downloaded
    
    Args:
        download_dir (str): Download directory path
        filename (str): Expected filename
        timeout (int): Maximum wait time in seconds
        
    Returns:
        bool: True if file downloaded, False otherwise
        
    Demonstrates:
        - File system monitoring
        - Custom wait logic
        - Timeout handling
    """
    end_time = time.time() + timeout
    
    while time.time() < end_time:
        # Check if file exists
        filepath = os.path.join(download_dir, filename)
        if os.path.exists(filepath):
            # Check if file is completely downloaded (not .crdownload or .part)
            if not filepath.endswith('.crdownload') and not filepath.endswith('.part'):
                return True
        time.sleep(0.5)
    
    return False


def get_download_path():
    """
    Get absolute download directory path
    
    Returns:
        str: Absolute download directory path
    """
    return os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..', 'downloads')
    )


def clean_directory(directory):
    """
    Clean all files in a directory
    
    Args:
        directory (str): Directory path to clean
        
    Demonstrates:
        - File system operations
        - Directory traversal
    """
    if os.path.exists(directory):
        for filename in os.listdir(directory):
            filepath = os.path.join(directory, filename)
            try:
                if os.path.isfile(filepath):
                    os.unlink(filepath)
            except Exception as e:
                print(f"Error deleting {filepath}: {e}")

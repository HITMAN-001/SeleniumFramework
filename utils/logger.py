"""
Logging Utility Module
Provides structured logging for test execution
Demonstrates: Python logging, file and console handlers, log formatting
"""

import logging
import os
from datetime import datetime


def setup_logger(name, log_file=None, level=logging.INFO):
    """
    Set up a logger with file and console handlers
    
    Args:
        name (str): Logger name
        log_file (str): Log file path (optional)
        level: Logging level
        
    Returns:
        logging.Logger: Configured logger instance
        
    Demonstrates:
        - Logger configuration
        - Multiple handlers (file + console)
        - Custom formatting
        - Log levels
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        # Create logs directory if it doesn't exist
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name, log_to_file=True):
    """
    Get a logger instance with automatic log file creation
    
    Args:
        name (str): Logger name
        log_to_file (bool): Whether to log to file
        
    Returns:
        logging.Logger: Configured logger instance
    """
    if log_to_file:
        # Create timestamped log file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        log_dir = os.path.join(os.path.dirname(__file__), '..', 'logs')
        log_file = os.path.join(log_dir, f'test_{timestamp}.log')
        return setup_logger(name, log_file)
    else:
        return setup_logger(name)

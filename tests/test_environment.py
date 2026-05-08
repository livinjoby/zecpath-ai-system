import os
import pytest

def test_folder_structure():
    """Verify all required directories were created"""
    required_folders = ['data', 'parsers', 'ats_engine', 'utils', 'logs']
    for folder in required_folders:
        assert os.path.isdir(folder), f"Missing directory: {folder}"

def test_logger_initialization():
    """Verify logger creates a log file"""
    from utils.logger_config import get_logger
    test_log = get_logger("test_module")
    test_log.info("Testing logging system")
    assert os.path.exists("logs/system.log")
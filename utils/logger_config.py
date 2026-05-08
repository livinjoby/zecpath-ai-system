import logging
import os

def get_logger(module_name):
    # Ensure logs directory exists
    if not os.path.exists('logs'):
        os.makedirs('logs')

    logger = logging.getLogger(module_name)
    logger.setLevel(logging.INFO)

    # Format: Timestamp - Module Name - Level - Message
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # File Handler (saves to logs folder)
    file_handler = logging.FileHandler(f'logs/system.log')
    file_handler.setFormatter(formatter)

    # Console Handler (prints to terminal)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger
import logging
import sys
from logging.handlers import RotatingFileHandler
from rich.logging import RichHandler
from src.config import settings

def get_logger(name: str) -> logging.Logger:
    """
    Configures and returns an industrial-grade logger with both console (Rich) 
    and rotating file handlers.
    """
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        logger.setLevel(getattr(logging, settings.log_level.upper(), logging.INFO))
        
        # 1. Console Handler using Rich for beautiful formatting
        console_handler = RichHandler(rich_tracebacks=True, markup=True)
        console_formatter = logging.Formatter("%(message)s")
        console_handler.setFormatter(console_formatter)
        
        # 2. File Handler (Rotating)
        file_handler = RotatingFileHandler(
            settings.log_file_path, 
            maxBytes=10 * 1024 * 1024, # 10 MB
            backupCount=5,
            encoding='utf-8'
        )
        file_formatter = logging.Formatter(
            "%(asctime)s - [%(name)s] - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
        )
        file_handler.setFormatter(file_formatter)
        
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        
        # Prevent propagation to root logger to avoid double printing
        logger.propagate = False
        
    return logger

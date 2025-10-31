from loguru import logger
import sys

logger.remove()
logger.add(sys.stdout, format="{time} | {level} | {message}", level="INFO")

def get_logger(name: str):
    return logger.bind(module=name)

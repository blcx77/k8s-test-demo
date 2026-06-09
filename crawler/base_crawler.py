from loguru import logger


class BaseCrawler:
    def __init__(self):
        logger.info("执行BaseCrawler的__init__")

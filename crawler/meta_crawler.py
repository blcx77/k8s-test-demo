from loguru import logger
from crawler.base_crawler import BaseCrawler


class MetaCrawler(BaseCrawler):
    def __init__(self):
        super().__init__()
        self.name = "MetaCrawler"
        self.version = "v1"

    def crawler(self) -> None:
        logger.info(f"版本信息: {self.name} {self.version}")

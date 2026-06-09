from loguru import logger
from crawler.base_crawler import BaseCrawler


class Mp4fileCrawler(BaseCrawler):
    def __init__(self):
        super().__init__()
        self.name = "Mp4fileCrawler"
        self.version = "v1"

    def crawler(self) -> None:
        logger.info(f"版本信息: {self.name} {self.version}")

import time
import random

from loguru import logger
from crawler.mp3file_crawler import Mp3fileCrawler

while True:
    # 模拟执行
    Mp3fileCrawler().crawler()
    logger.debug("=" * 50)
    time.sleep(random.randint(1, 3))

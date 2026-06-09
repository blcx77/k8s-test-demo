import time
import random

from loguru import logger
from crawler.mp4file_crawler import Mp4fileCrawler

while True:
    # 模拟执行
    Mp4fileCrawler().crawler()
    logger.debug("=" * 50)
    time.sleep(random.randint(1, 3))

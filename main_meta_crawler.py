import time
import random
from loguru import logger
from crawler.meta_crawler import MetaCrawler

while True:
    # 模拟执行
    MetaCrawler().crawler()
    logger.debug("=" * 50)
    time.sleep(random.randint(1, 3))

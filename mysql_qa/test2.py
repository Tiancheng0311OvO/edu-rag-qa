import os
import sys

mysql_qa_path = os.path.dirname(__file__)
qa_dir = os.path.dirname(mysql_qa_path)
sys.path.insert(0, qa_dir)
sys.path.insert(0, mysql_qa_path)

from base.logger import logger
logger.info("hello")

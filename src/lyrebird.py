import pynput 
import logging
from util.logger_util import get_logger
from util.wings import on_press

logger = get_logger('lyrebird', level=logging.DEBUG)

#Checking my function locally 
keys = ''

if __name__ == '__main__':
    logger.info("Starting KeyLogger")
    on_press(keys)
    print('Heyyyy iam reading all')
    logger.info("Done with Keylogger")


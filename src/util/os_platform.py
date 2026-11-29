import os 
import platform
import getpass 

try: 
    os_name = platform.system()
    if not os_name:
        raise ValueError("Unable to detect operating system.")
    
    username = getpass.getuser()
    if not username:
        raise ValueError("Unable to detect username.")
    
except (OSError, ValueError, KeyError) as e: 
    print(f"Unable to get OS and USER information : {e}")

os_list = ["Windows", "Darwin", "Linux"]

def os_platform_checker():
    global os_name, os_list
    if os_name in os_list:
        return f"OS: {os_name} | Username: {username}"
    return f"Running on another OS: {os_name}"


if __name__ == '__main__':
    print("CODE START")
    beep = os_platform_checker()
    print(beep)
    print("CODE END")

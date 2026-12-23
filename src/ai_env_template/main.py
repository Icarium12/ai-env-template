import os
import platform
import psutil
from dotenv import load_dotenv

load_dotenv()

REQUIRED_KEYS = ["GEMINI_API_KEY"]

def check_required_keys(REQUIRED_KEYS):
    missing_keys = [key for key in REQUIRED_KEYS if not os.getenv(key)]

    if missing_keys:
        raise EnvironmentError(
            f"Missing required environment variables: {', '.join(missing_keys)}"
        )
    else:
        return "No missing keys"

def check_system():
    # Python Version
    print(f"Python Version: {platform.python_version()}")

    # Operating System
    print(f"OS: {platform.system()} {platform.release()} ({platform.machine()})")

    # RAM (converted from bytes to GB)
    ram = psutil.virtual_memory()
    total_gb = ram.total / (1024 ** 3)
    available_gb = ram.available / (1024 ** 3)

    print(f"Total RAM: {total_gb:.2f} GB")
    print(f"Available RAM: {available_gb:.2f} GB ({ram.percent}% used)")

if __name__ == "__main__":
    print(check_required_keys(REQUIRED_KEYS))
    check_system()
    print("Exit with code 0")

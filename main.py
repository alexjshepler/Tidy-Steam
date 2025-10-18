import os
import sys
import time

from tkinter import filedialog

# Detects if we're on Windows, WSL (Windows Subsystem for Linux), MacOS, or Linux
def detect_platform():
    # Check if Windows
    if sys.platform == 'win32':
        return "windows"
    
    # Check if WSL
    try:
        with open("/proc/sys/kernel/osrelease", "r", encoding="utf-8") as f:
            if "microsoft" in f.read().lower():
                return "wsl"
    except FileNotFoundError:
        pass
    
    # Check if MacOS
    if sys.platform == 'darwin':
        return 'mac'
    
    # Check if Linux
    if sys.platform.startswith('linux'):
        return 'linux'

# Return the default path to steam
def get_default_path():
    # Get platform
    platform = detect_platform()

    match platform:
        case "windows":
            return r"C:/Program Files (x86)/Steam"
        case "wsl":
            return r"/mnt/c/Program Files (x86)/Steam"
        case "mac":
            return r"~/Library/Application Support/Steam"
        case "linux":
            # Use modern location; fallback to legacy location if
            modern_path = r'~/.local/share/Steam'
            legacy_path = r'~/.steam/steam'
            
            if os.path.exists(modern_path):
                return modern_path
            else:
                return legacy_path
            
        case _:
            return "UNSUPPORTED PLATFORM"

# TODO: Check if the path contains the Steam executable
# Checks to see if the default path contains the steam executable and if it doesn't, ask the user to provide the path to Steam
def check_steam_path(default_path):
    if os.path.exists(default_path):
        return default_path

# Check for multiple users. If there are multiple users, get the 

# userdata/342593712/config/cloudstorage/cloud-storage-namespace-1.json
def main():
    steam_path = get_default_path()
    steam_path = check_steam_path(steam_path)

if __name__ == '__main__':
    main()

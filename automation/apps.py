import os
import subprocess
import json
from rapidfuzz import process

SEARCH_PATHS = [
    os.path.expanduser("~/Desktop"),
    os.path.expanduser("~/Documents"),
    os.path.expanduser("~/Downloads")
]

def get_start_apps():
    """
    Returns dictionary:
    {
        "calculator": "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App",
        ...
    }
    """

    try:
        command = 'powershell "Get-StartApps | ConvertTo-Json"'
        output = subprocess.check_output(command, shell=True).decode()

        data = json.loads(output)

        apps = {}

        # If only one app exists, PowerShell returns dict not list
        if isinstance(data, dict):
            apps[data["Name"].lower()] = data["AppID"]
        else:
            for item in data:
                apps[item["Name"].lower()] = item["AppID"]

        return apps

    except Exception as e:
        print("Error fetching apps:", e)
        return {}


def open_by_appid(appid):
    subprocess.Popen(f'explorer shell:AppsFolder\\{appid}', shell=True)


def search_and_open_file(filename):
    for base_path in SEARCH_PATHS:
        for root, dirs, files in os.walk(base_path):
            for file in files:
                if filename.lower() in file.lower():
                    os.startfile(os.path.join(root, file))
                    return True
    return False


def open_app(command_text):

    app_name = command_text.lower().replace("open", "").strip()

    if not app_name:
        return False

    # Explicit Safe Mapping (Most Important)
    safe_apps = {
        "vs code": ["code", "."],
    "vscode": ["code", "."],
    "visual studio code": ["code", "."],
        "chrome": "chrome",
        "notepad": "notepad",
        "calculator": "calc"
    }

    if app_name in safe_apps:
        try:
            subprocess.Popen(safe_apps[app_name],shell=True)
            return True
        except:
            return False

    # Fuzzy match real start menu apps
    apps = get_start_apps()

    if apps:
        match, score, _ = process.extractOne(app_name, apps.keys())

        if score > 75:
            open_by_appid(apps[match])
            return True



    #File search fallback
    if search_and_open_file(app_name):
        return True

    return False

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

PROFILE_MAP = {
    "mihir": "Default",
    "ashok": "Profile 1",
    "personal": "Default",
    "work": "Profile 1"
}

def open_chrome_profile(profile_key="mihir", url=None):

    profile = PROFILE_MAP.get(profile_key.lower(), "Default")

    command = [
        CHROME_PATH,
        f'--profile-directory={profile}'
    ]

    if url:
        command.append(url)

    subprocess.Popen(command)

    return f"Opening Chrome with {profile_key} profile."
import subprocess



def open_app(query):
    app_name = query.lower().strip()

    if app_name in apps:
        return apps[app_name]()

    return "App not found"

def open_youtube(_=None):
    subprocess.Popen([
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--processStart","https://www.youtube.com/"
    ])
    return "youtube opened"


def open_instagram(_=None):
    subprocess.Popen([
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--processStart","https://www.instagram.com/"
    ])
    return "instagram opened"

def open_chrome(_=None):
    subprocess.Popen([
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--processStart"
    ])
    return "chrome opened"

def open_github(_=None):
    subprocess.Popen([
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--processStart" , "https://www.github.com/"
    ])
    return "github opened"


def open_discord(_=None):
    subprocess.Popen([
        r"C:\Users\home\AppData\Local\Discord\Update.exe",
        "--processStart",
        "Discord.exe"
    ])

    return "Discord opened"


apps = {
    "discord": open_discord,
    "chrome": open_chrome,
    "instagram": open_instagram,
    "youtube": open_youtube,
    "github" : open_github,
}

import datetime
from web import search_web
from app import open_app
from files import open_file, find_file
from ai import ask_ai_with_context
from memory import save_memory, get_memory, list_memories, delete_memory
import subprocess

def youtube_search(query):
    url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
    subprocess.Popen([
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "--processStart",url
        ])
    return "Opened YouTube search"

def google_search(query):
    url =f"https://www.google.com/search?q={query.replace(' ', '+')}"
    subprocess.Popen([
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "--processStart",url
        ])
    return "Opened google search"
def web_research(query):
    if not query:
        return "Please enter something to search."

    context = search_web(query)

    if context.startswith("Search error:") or context == "No results found.":
        return context

    return ask_ai_with_context(query, context)

def get_time(_=None):
    return datetime.datetime.now().strftime("%H:%M:%S")

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "error"
    

# ===== save ==== 
def save(text):
    f=open("notes.txt","a")
    f.write(text +"\n")
    return "saved"


def read(_=None):
    f=open("notes.txt","r")
    return f.read()

def remember_tool(data):
    if "=" not in data:
        return "Use the format: remember key = value (e.g. remember name = Melek)"
    key, value = data.split("=", 1)
    return save_memory(key, value)


def recall_tool(key):
    if not key.strip():
        return "Please specify what to recall (e.g. recall name)"
    return get_memory(key)


def memories_tool(_=""):
    return list_memories()


def forget_tool(key):
    if not key.strip():
        return "Please specify what to forget (e.g. forget city)"
    return delete_memory(key)

tools = {
    "time": get_time,
    "calc": calculator,
    "save": save,
    "read": read,
    "youtube": youtube_search,
    "google": google_search,
    "open": open_app,
    "file": open_file,
    "find": find_file,
    "web": web_research,
    "remember": remember_tool,
    "recall": recall_tool,
    "memories": memories_tool,
    "forget": forget_tool

}

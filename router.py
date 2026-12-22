# ===== ROUTER (decision simple) =====
def route(user_input):
    user_input = user_input.lower().strip()
    if user_input.startswith("remember "):
        return "remember", user_input[9:].strip()

    if user_input.startswith("recall "):
        return "recall", user_input[7:].strip()

    if user_input in ("memories", "list memories"):
        return "memories", ""

    if user_input.startswith("forget "):
        return "forget", user_input[7:].strip()
    
    if user_input.startswith("web "):
        return "web", user_input[4:].strip()
    
    if "open " in user_input:
        target = user_input[5:].strip()
        apps = ["discord", "chrome","instagram","youtube","github"]
        folders = ["downloads", "documents", "desktop"]
        if target in apps:
           return "open", target
        if target in folders:
           return "file", target
        
    if "search" in user_input:
         if "youtube" in user_input :
             return "youtube", user_input[15:]
         return "google" , user_input[7:]
    
    if "find "in user_input :
        return "find", user_input[5:].strip()
    
    if "save" in user_input:
        return "save", user_input[5:]
    
    if "notes" in user_input:
        return "read","" 
    
    if "time" == user_input:
        return "time", ""
    
    if "calc" in user_input:
        return "calc", user_input[5:]
    
    return "ai", user_input


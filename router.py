import re

# ===== قائمة التطبيقات والمجلدات المدعومة في أمر open =====
APPS = {"discord", "chrome", "instagram", "youtube", "github"}
FOLDERS = {"downloads", "documents", "desktop"}

OPEN_PATTERN = re.compile(r"^open\s+(?P<target>.+)$", re.IGNORECASE)

# ===== جدول القواعد (مترجَم مسبقاً لأقصى سرعة) =====
# الترتيب مهم: الأنماط الأدق (مثل youtube) توضع قبل الأنماط الأعم (مثل google)
ROUTES = [
    # الذاكرة (Memory)
    ("remember", re.compile(r"^(?:remember|save memory)\s+(?P<arg>.+)$", re.IGNORECASE)),
    ("recall", re.compile(r"^(?:recall|get memory)\s+(?P<arg>.+)$", re.IGNORECASE)),
    ("memories", re.compile(r"^(?:memories|list memories|show memories|my memories)$", re.IGNORECASE)),
    ("forget", re.compile(r"^(?:forget|delete memory)\s+(?P<arg>.+)$", re.IGNORECASE)),

    # البحث الذكي عبر الإنترنت (Web Research)
    ("web", re.compile(r"^(?:web|web search|research)\s+(?P<arg>.+)$", re.IGNORECASE)),

    # البحث في يوتيوب (يجب أن يكون قبل جوجل)
    ("youtube", re.compile(r"^(?:search\s+(?:on\s+)?youtube(?:\s+for)?|youtube(?:\s+search)?|yt)\s+(?P<arg>.+)$", re.IGNORECASE)),
    ("youtube", re.compile(r"^search\s+(?:for\s+)?(?P<arg>.+?)\s+(?:on|in)\s+(?:youtube|yt)$", re.IGNORECASE)),

    # البحث في جوجل
    ("google", re.compile(r"^(?:search\s+(?:on\s+)?google(?:\s+for)?|google(?:\s+search)?|search(?:\s+for)?)\s+(?P<arg>.+)$", re.IGNORECASE)),
    ("google", re.compile(r"^search\s+(?:for\s+)?(?P<arg>.+?)\s+(?:on|in)\s+(?:google|chrome)$", re.IGNORECASE)),
    # البحث عن الملفات
    ("find", re.compile(r"^(?:find|locate)\s+(?:file\s+)?(?P<arg>.+)$", re.IGNORECASE)),

    # الملاحظات (Notes)
    ("save", re.compile(r"^(?:save|note|add note)\s+(?P<arg>.+)$", re.IGNORECASE)),
    ("read", re.compile(r"^(?:notes|read notes|show notes|my notes)$", re.IGNORECASE)),

    # الوقت
    ("time", re.compile(r"^(?:time|what(?:'s| is) the time|what time is it|current time)\??$", re.IGNORECASE)),

    # الآلة الحاسبة
    ("calc", re.compile(r"^(?:calc|calculate|compute)\s+(?P<arg>.+)$", re.IGNORECASE)),
]


def route(user_input: str):
    text = user_input.strip()
    if not text:
        return "ai", ""

    # فحص أمر open بشكل خاص للتمييز بين التطبيقات والمجلدات
    open_match = OPEN_PATTERN.match(text)
    if open_match:
        target = open_match.group("target").strip().lower()
        if target in APPS:
            return "open", target
        if target in FOLDERS:
            return "file", target

    # فحص باقي القواعد بالترتيب
    for tool_name, pattern in ROUTES:
        match = pattern.match(text)
        if match:
            arg = match.group("arg").strip() if "arg" in pattern.groupindex else ""
            return tool_name, arg

    # أي جملة أخرى تذهب مباشرة إلى Ollama
    return "ai", text
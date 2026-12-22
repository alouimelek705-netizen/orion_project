import os

HOME = os.path.expanduser("~")

FOLDERS = {
    "downloads": os.path.join(HOME, "Downloads"),
    "documents": os.path.join(HOME, "Documents"),
    "desktop": os.path.join(HOME, "Desktop"),
}

# المجلدات الثقيلة ومجلدات النظام التي يتم تجاهلها أثناء البحث
IGNORED_DIRS = {
    "appdata",
    "venv",
    ".venv",
    "node_modules",
    ".git",
    "__pycache__",
    ".cache",
    ".vscode",
    ".idea",
    "anaconda3",
    "miniconda3",
    "scoop",
    "intel",
}


def open_file(file: str) -> str:
    name = file.lower().strip()

    if name in FOLDERS:
        path = FOLDERS[name]
        if os.path.exists(path):
            try:
                os.startfile(path)
                return f"Opened: {path}"
            except OSError as e:
                return f"Could not open folder: {e}"
        return "Folder does not exist"

    return "File or folder not found"


def _search_in_directory(base_dir: str, query: str, skip_paths=None, max_results: int = 5):
    """يبحث داخل مجلد مع تجاهل مجلدات النظام والمجلدات المخفية أو التي تم فحصها مسبقاً."""
    skip_paths = skip_paths or set()
    partial_matches = []

    for root, dirs, filenames in os.walk(base_dir):
        # تعديل dirs[:] في مكانه يمنع os.walk من الدخول أصلاً إلى هذه المجلدات
        dirs[:] = [
            d for d in dirs
            if d.lower() not in IGNORED_DIRS
            and not d.startswith(".")
            and os.path.normcase(os.path.join(root, d)) not in skip_paths
        ]

        for filename in filenames:
            name_lower = filename.lower()
            full_path = os.path.join(root, filename)

            # مطابقة تامة (مع الامتداد أو بدونه)
            name_without_ext = os.path.splitext(name_lower)[0]
            if name_lower == query or name_without_ext == query:
                return full_path, []

            # مطابقة جزئية
            if query in name_lower and len(partial_matches) < max_results:
                partial_matches.append(full_path)

    return None, partial_matches


def find_file(filename: str) -> str:
    query = filename.lower().strip()
    if not query:
        return "Please specify a file name."

    priority_dirs = [p for p in FOLDERS.values() if os.path.exists(p)]
    partial_matches = []
    seen = set()

    # 1. بحث ذو أولوية في Downloads و Documents و Desktop أولاً
    for directory in priority_dirs:
        exact, partials = _search_in_directory(directory, query)
        if exact:
            try:
                os.startfile(exact)
                return f"Opened: {exact}"
            except OSError as e:
                return f"Found file, but could not open it: {exact} ({e})"

        for p in partials:
            if p not in seen and len(partial_matches) < 5:
                seen.add(p)
                partial_matches.append(p)

    # 2. إذا لم يُعثر على شيء، يوسّع البحث لبقية مجلد المستخدم بدون تكرار ما فُحص
    if not partial_matches:
        already_searched = {os.path.normcase(p) for p in priority_dirs}
        exact, partials = _search_in_directory(HOME, query, skip_paths=already_searched)
        if exact:
            try:
                os.startfile(exact)
                return f"Opened: {exact}"
            except OSError as e:
                return f"Found file, but could not open it: {exact} ({e})"
        partial_matches = partials

    # 3. فتح تلقائي إذا كانت هناك نتيجة جزئية واحدة فقط، وإلا عرض قائمة بالنتائج
    if len(partial_matches) == 1:
        path = partial_matches[0]
        try:
            os.startfile(path)
            return f"Opened: {path}"
        except OSError as e:
            return f"Found file, but could not open it: {path} ({e})"

    if partial_matches:
        results = "\n".join(f"- {p}" for p in partial_matches)
        return f"Multiple files found:\n{results}"

    return "File not found"
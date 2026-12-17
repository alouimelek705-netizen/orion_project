from ddgs import DDGS


def search_web(query, max_results=3):
    try:
        results = DDGS().text(query, max_results=max_results)
    except Exception as e:
        return f"Search error: {e}"

    if not results:
        return "No results found."

    context = ""
    for i, item in enumerate(results, start=1):
        title = item.get("title", "No title")
        body = item.get("body", "No description")
        link = item.get("href", "")
        context += f"[{i}] {title}\n{body}\nSource: {link}\n\n"

    return context.strip()
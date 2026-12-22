import ollama
from memory import list_memories

ASSISTANT_NAME = "Orion"
CREATOR_NAME = "Melek"
MODEL_NAME = "llama3.2:1b"

conversation = []


def _chat_with_ollama(messages: list[dict]) -> tuple[str | None, str | None]:
    """يرسل الرسائل إلى Ollama مع معالجة الأخطاء وضبط التكرار والعشوائية."""
    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages,
            options={
                "temperature": 0.4,     # أقل عشوائية وتركيز أعلى
                "repeat_penalty": 1.15, # يقلل تكرار نفس الجملة
            },
        )
        return response["message"]["content"], None
    # ... باقي الـ except كما هو

    except ollama.ResponseError as e:
        if e.status_code == 404:
            return None, (
                f"Model '{MODEL_NAME}' is not installed. "
                f"Run 'ollama pull {MODEL_NAME}' in the terminal."
            )
        return None, f"Ollama error: {e.error}"

    except Exception as e:
        error_text = str(e).lower()
        if "connect" in error_text or "refused" in error_text or "failed" in error_text:
            return None, (
                "Cannot connect to Ollama. Make sure the Ollama service is running "
                "and try again."
            )
        return None, f"Unexpected AI error: {e}"


def ask_ai(prompt: str) -> str:
    memories = list_memories()

    system_prompt = (
        f"You are {ASSISTANT_NAME}, a helpful desktop AI assistant. "
        f"You are talking directly to {CREATOR_NAME}, who created you and gave you your name. "
        "Refer to yourself as 'I' and talk to the user directly as 'you'. "
        "Give short, clear, and direct answers. "
        "Do not pretend to browse files or create menus."
    )

    if memories != "Memory is empty.":
        system_prompt += (
            f"\n\nSaved facts from permanent memory:\n{memories}\n"
            "Always respect and use these saved facts when answering."
        )

    messages = (
        [{"role": "system", "content": system_prompt}]
        + conversation[-10:]
        + [{"role": "user", "content": prompt}]
    )

    reply, error = _chat_with_ollama(messages)
    if error:
        return error

    conversation.append({"role": "user", "content": prompt})
    conversation.append({"role": "assistant", "content": reply})

    return reply


def ask_ai_with_context(question: str, context: str) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                f"Your name is {ASSISTANT_NAME}, a helpful assistant for {CREATOR_NAME}. "
                "Answer the user's question clearly and concisely using ONLY the web search results provided. "
                "If the answer is not in the results, say you could not find it."
            ),
        },
        {
            "role": "user",
            "content": f"Web search results:\n{context}\n\nQuestion: {question}",
        },
    ]

    reply, error = _chat_with_ollama(messages)
    if error:
        return error

    return reply
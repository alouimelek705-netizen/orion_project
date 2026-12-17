import ollama
import ollama
from memory import list_memories

conversation = []

messages = []


def ask_ai(prompt):
    memories = list_memories()

    system_prompt = (
        "You are a helpful desktop assistant (default name: Jarvis, unless memory specifies another name). "
        "Keep your answers clear and concise."
    )

    if memories != "Memory is empty.":
        system_prompt += (
            f"\n\nSaved facts from permanent memory:\n{memories}\n"
            "Always respect and use these saved facts when answering."
        )

    conversation.append({"role": "user", "content": prompt})

    messages = [{"role": "system", "content": system_prompt}] + conversation[-10:]

    response = ollama.chat(
        model="llama3.2:1b",
        messages=messages
    )

    reply = response["message"]["content"]
    conversation.append({"role": "assistant", "content": reply})

    return reply

def ask_ai_with_context(question, context):
    messages = [
        {
            "role": "system",
            "content": (
                "You are Jarvis, a helpful assistant. "
                "Answer the user's question clearly and concisely using ONLY the web search results provided. "
                "If the answer is not in the results, say you could not find it."
            )
        },
        {
            "role": "user",
            "content": f"Web search results:\n{context}\n\nQuestion: {question}"
        }
    ]

    response = ollama.chat(
        model="llama3.2:1b",
        messages=messages
    )

    return response["message"]["content"]



import ollama

DEFAULT_MODEL = "qwen2.5:7b"

def ask_ollama(prompt: str, model: str = DEFAULT_MODEL) -> str:
    response = ollama.chat(
        model=model, 
        messages=[
        {
            "role": "user",
            "content": prompt,
        }
    ],
    )
    return response["message"]["content"]
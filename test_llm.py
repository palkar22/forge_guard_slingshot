from core.llm import ask_llm

response = ask_llm([
    {"role": "user", "content": "Say hello"}
])

print(response)

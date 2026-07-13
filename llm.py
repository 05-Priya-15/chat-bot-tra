from groq import Groq

client = Groq(api_key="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")

def ask_llm(messages):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    return response.choices[0].message.content
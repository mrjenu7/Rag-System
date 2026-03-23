import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def load_knowledge():
    with open("knowledge.txt", "r") as f:
        return f.read()

def get_rag_response(user_query):

    knowledge = load_knowledge()

    prompt = f"""
Use the following knowledge to answer the question:

Knowledge:
{knowledge}

Question:
{user_query}

Answer clearly.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    print("API Response:", result)

    # ✅ Safe handling
    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error from API: {result}"
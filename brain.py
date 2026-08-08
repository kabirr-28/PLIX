import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("YOUR_API_KEY"))
def ask_plix(prompt: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": open("personality.txt").read()},
            {"role": "user", "content": prompt}
        ],
        max_tokens=500
    )
    return response.choices[0].message.content

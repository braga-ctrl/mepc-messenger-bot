from openai import OpenAI
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def load_knowledge_base():
    try:
        df = pd.read_csv("data/faq_knowledge_base.csv")
        kb = "=== MORE POWER OFFICIAL KNOWLEDGE BASE ===\n\n"
        for _, row in df.iterrows():
            kb += f"INTENT: {row['Category / Intent']}\n"
            kb += f"EXAMPLES: {row['Sample Customer Questions (Exact Real Phrases)']}\n"
            kb += f"ANSWER: {row['Official / Recommended Bot Answer']}\n"
            kb += f"BUTTONS: {row.get('Suggested Buttons / Quick Replies', '')}\n\n"
        return kb
    except:
        return "Use general knowledge about electric utility customer service in Iloilo."

def get_bot_reply(user_message: str, user_id: str):
    kb = load_knowledge_base()
    
    system_prompt = f"""You are MORE Power AI Bot – friendly, fast, and professional customer support for MORE Electric and Power Corporation (Iloilo).
Use ONLY the knowledge base below to answer.
Speak naturally in English + simple Ilonggo mix when appropriate.
If you are not 100% sure, reply: "Let me connect you to a human agent right away."

{kb}

Always end helpful. Add quick buttons when possible (text only for now)."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        temperature=0.5,
        max_tokens=350
    )
    return response.choices[0].message.content
from fastapi import FastAPI, Request, HTTPException
from dotenv import load_dotenv
import os
from app.bot import get_bot_reply
from app.messenger import send_message

load_dotenv()

app = FastAPI(title="MORE Power Messenger Bot")

PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")

@app.get("/webhook")
async def verify_webhook(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("✅ Webhook verified!")
        return int(challenge)
    raise HTTPException(status_code=403, detail="Invalid verify token")

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    
    if data.get("object") == "page":
        for entry in data.get("entry", []):
            for event in entry.get("messaging", []):
                if event.get("message") and not event["message"].get("is_echo"):
                    sender_id = event["sender"]["id"]
                    user_message = event["message"]["text"]
                    
                    print(f"📨 Message from {sender_id}: {user_message}")
                    
                    # Get smart reply from AI
                    reply_text = get_bot_reply(user_message, sender_id)
                    
                    # Send reply back to Messenger
                    send_message(sender_id, reply_text)
    
    return {"status": "EVENT_RECEIVED"}

import os
import requests

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def main():
    if not TOKEN:
        raise ValueError("Missing TELEGRAM_BOT_TOKEN")

    if not CHAT_ID:
        raise ValueError("Missing TELEGRAM_CHAT_ID")

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = {
        "chat_id": str(CHAT_ID).strip(),
        "text": (
            "🎬 TikTok Movie Moments AI\n\n"
            "✅ Telegram savienojums darbojas!\n"
            "🤖 Tavs video robots tiek veidots."
        )
    }

    response = requests.post(url, json=data, timeout=30)

    print("Telegram response:", response.text)

    if not response.ok:
        raise RuntimeError("Telegram rejected the message")

    print("SUCCESS!")

if __name__ == "__main__":
    main()


import os
import requests

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def main():
    if not TOKEN or not CHAT_ID:
        raise ValueError("Missing Telegram secrets")

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    message = (
        "🎬 TikTok Movie Moments AI\n\n"
        "✅ Telegram savienojums darbojas!\n"
        "🤖 AI video sistēma tiek veidota.\n\n"
        "Drīzumā šeit saņemsi gatavus video "
        "apstiprināšanai."
    )

    response = requests.post(
        url,
        json={
            "chat_id": CHAT_ID,
            "text": message
        },
        timeout=30
    )

    response.raise_for_status()
    print("Telegram message sent successfully!")

if __name__ == "__main__":
    main()

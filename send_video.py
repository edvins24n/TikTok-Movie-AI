
import os
import requests

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def main():
    if not TOKEN or not CHAT_ID:
        raise ValueError("Missing Telegram settings")

    video_path = "movie_moment.mp4"

    if not os.path.exists(video_path):
        raise FileNotFoundError(video_path)

    url = f"https://api.telegram.org/bot{TOKEN}/sendVideo"

    with open(video_path, "rb") as video:
        response = requests.post(
            url,
            data={
                "chat_id": CHAT_ID,
                "caption": (
                    "🎬 TikTok Movie Moments AI\n\n"
                    "Your new video is ready!\n"
                    "Please review before publishing."
                )
            },
            files={"video": video},
            timeout=180
        )

    print("Telegram response:", response.text)
    response.raise_for_status()

    print("VIDEO SENT SUCCESSFULLY!")

if __name__ == "__main__":
    main()

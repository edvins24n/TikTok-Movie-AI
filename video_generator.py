
import asyncio
import os
from PIL import Image, ImageDraw, ImageFont
import edge_tts
from moviepy import (
    AudioFileClip,
    ImageClip,
    CompositeVideoClip
)

WIDTH = 1080
HEIGHT = 1920
OUTPUT = "movie_moment.mp4"

SCRIPT = """
What if one decision could change everything?
In this story, a mysterious discovery
turns an ordinary day into a nightmare.
But the biggest surprise is still coming.
Would you have made the same decision?
Follow for more movie stories!
"""

async def create_voice():
    voice = edge_tts.Communicate(
        SCRIPT,
        voice="en-US-GuyNeural",
        rate="+5%"
    )
    await voice.save("voice.mp3")

def create_background():
    image = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        (15, 15, 30)
    )

    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            65
        )
    except OSError:
        font = ImageFont.load_default()

    draw.text(
        (90, 650),
        "MOVIE MOMENTS",
        font=font,
        fill="white"
    )

    draw.text(
        (90, 800),
        "THE STORY YOU",
        font=font,
        fill="white"
    )

    draw.text(
        (90, 900),
        "WON'T FORGET",
        font=font,
        fill="white"
    )

    image.save("background.png")

def create_video():
    asyncio.run(create_voice())
    create_background()

    audio = AudioFileClip("voice.mp3")
    duration = audio.duration

    background = (
        ImageClip("background.png")
        .with_duration(duration)
    )

    video = CompositeVideoClip(
        [background],
        size=(WIDTH, HEIGHT)
    ).with_audio(audio)

    video.write_videofile(
        OUTPUT,
        fps=30,
        codec="libx264",
        audio_codec="aac"
    )

    video.close()
    audio.close()

    print("VIDEO CREATED:", OUTPUT)

if __name__ == "__main__":
    create_video()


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
In this story, a mysterious discovery turns an ordinary day into a nightmare.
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

def get_font(size):
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            size
        )
    except OSError:
        return ImageFont.load_default()

def create_subtitle(text, filename):
    image = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    font = get_font(54)

    words = text.split()
    lines = []
    current = ""

    for word in words:
        test = (current + " " + word).strip()
        if draw.textbbox((0, 0), test, font=font)[2] > 900:
            lines.append(current)
            current = word
        else:
            current = test

    if current:
        lines.append(current)

    y = 1250
    for line in lines:
        box = draw.textbbox((0, 0), line, font=font)
        x = (WIDTH - (box[2] - box[0])) // 2

        draw.text(
            (x, y),
            line,
            font=font,
            fill="white",
            stroke_width=3,
            stroke_fill="black"
        )
        y += 75

    image.save(filename)

def create_video():
    asyncio.run(create_voice())

    audio = AudioFileClip("voice.mp3")
    duration = audio.duration

    background_image = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        (15, 15, 30)
    )
    draw = ImageDraw.Draw(background_image)
    font = get_font(65)

    draw.text((90, 650), "MOVIE MOMENTS",
              font=font, fill="white")
    draw.text((90, 800), "THE STORY YOU",
              font=font, fill="white")
    draw.text((90, 900), "WON'T FORGET",
              font=font, fill="white")

    background_image.save("background.png")

    background = ImageClip(
        "background.png"
    ).with_duration(duration)

    subtitle = create_subtitle(SCRIPT, "subtitle.png")

    subtitle_clip = (
        ImageClip("subtitle.png")
        .with_duration(duration)
    )

    video = CompositeVideoClip(
        [background, subtitle_clip],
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

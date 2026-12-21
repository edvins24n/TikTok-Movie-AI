
import asyncio
import os
from PIL import Image, ImageDraw, ImageFont
import edge_tts
from moviepy import (
    AudioFileClip,
    ImageClip,
    CompositeVideoClip
)
from ai_images import search_image

WIDTH = 1080
HEIGHT = 1920
OUTPUT = "movie_moment.mp4"

SCRIPT = """
What if one decision could change everything?
A mysterious discovery leads to an abandoned house.
But something inside is waiting.
And nobody knows what happens next.
Would you dare to enter?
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

def make_background():
    image = Image.new("RGB", (WIDTH, HEIGHT), (15, 15, 30))
    draw = ImageDraw.Draw(image)
    draw.text((70, 650), "MOVIE MOMENTS",
              font=get_font(65), fill="white")
    image.save("background.png")

def create_subtitle(text):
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

    y = 1300
    for line in lines:
        bounds = draw.textbbox((0, 0), line, font=font)
        x = (WIDTH - (bounds[2] - bounds[0])) // 2
        draw.text(
            (x, y), line, font=font, fill="white",
            stroke_width=3, stroke_fill="black"
        )
        y += 75

    image.save("subtitle.png")

def create_video():
    asyncio.run(create_voice())

    image1 = search_image(
        "mysterious forest", "scene1.jpg"
    )
    image2 = search_image(
        "abandoned house", "scene2.jpg"
    )

    audio = AudioFileClip("voice.mp3")
    duration = audio.duration

    make_background()
    create_subtitle(SCRIPT)

    background = ImageClip(
        "background.png"
    ).with_duration(duration)

    scene1 = (
        ImageClip(image1)
        .resized(height=HEIGHT)
        .with_duration(duration / 2)
        .with_start(0)
        .with_position("center")
    )

    scene2 = (
        ImageClip(image2)
        .resized(height=HEIGHT)
        .with_duration(duration / 2)
        .with_start(duration / 2)
        .with_position("center")
    )

    subtitle = (
        ImageClip("subtitle.png")
        .with_duration(duration)
    )

    video = CompositeVideoClip(
        [background, scene1, scene2, subtitle],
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

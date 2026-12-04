import os
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import ImageClip, AudioFileClip

os.makedirs("output", exist_ok=True)

text = (
    "Magandang araw! Ito ang ating Gospel ngayong araw. "
    "Sinasabi sa Mateo 5:16, paliwanagin ninyo ang inyong ilaw "
    "sa harap ng mga tao upang luwalhatiin nila ang inyong Ama "
    "na nasa langit. Nawa ay gabayan tayo ng Diyos araw-araw. Amen."
)

image = Image.new("RGB", (720, 1280), (20, 30, 55))
draw = ImageDraw.Draw(image)

font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 38
)

draw.text((360, 400), "DAILY GOSPEL", fill="gold",
          font=font, anchor="mm")

draw.multiline_text(
    (360, 640),
    "Ang Salita\nng Diyos\n\nMateo 5:16\n\nAmen.",
    fill="white",
    font=font,
    anchor="mm",
    align="center",
    spacing=20
)

image.save("output/background.png")

tts = gTTS(text=text, lang="tl")
tts.save("output/voice.mp3")

audio = AudioFileClip("output/voice.mp3")
video = ImageClip("output/background.png").set_duration(audio.duration)
video = video.set_audio(audio)

video.write_videofile(
    "output/gospel_video.mp4",
    fps=24,
    codec="libx264",
    audio_codec="aac"
)

video.close()
audio.close()

print("Gospel video successfully created!")

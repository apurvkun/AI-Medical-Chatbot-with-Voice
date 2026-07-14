# if you dont use pipenv uncomment the following:
# from dotenv import load_dotenv
# load_dotenv()

#Step1a: Setup Text to Speech–TTS–model with gTTS
import os
from gtts import gTTS

def text_to_speech_with_gtts_old(input_text, output_filepath):
    language="en"

    audioobj= gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)


input_text="Hi this is Ai with Apurv!"
text_to_speech_with_gtts_old(input_text=input_text, output_filepath="gtts_testing.mp3")

#Step1b: Setup Text to Speech–TTS–model with Edge TTS (free, no API key needed)
import asyncio
import edge_tts

def text_to_speech_with_edgetts_old(input_text, output_filepath, voice="en-US-AriaNeural"):
    async def _generate():
        communicate = edge_tts.Communicate(text=input_text, voice=voice)
        await communicate.save(output_filepath)

    asyncio.run(_generate())


text_to_speech_with_edgetts_old(input_text, output_filepath="edgetts_testing.mp3")

#Step2: Use Model for Text output to Voice

import subprocess
import platform

def play_audio(output_filepath):
    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")


def text_to_speech_with_gtts(input_text, output_filepath):
    language="en"

    audioobj= gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)
    play_audio(output_filepath)


input_text="Hi this is Ai with Apurv, autoplay testing!"
text_to_speech_with_gtts(input_text=input_text, output_filepath="gtts_testing_autoplay.mp3")


def text_to_speech_with_edgetts(input_text, output_filepath, voice="en-US-AriaNeural"):
    async def _generate():
        communicate = edge_tts.Communicate(text=input_text, voice=voice)
        await communicate.save(output_filepath)

    asyncio.run(_generate())
    play_audio(output_filepath)

text_to_speech_with_edgetts(input_text, output_filepath="edgetts_testing_autoplay.mp3")
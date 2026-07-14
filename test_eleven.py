from elevenlabs.client import ElevenLabs
import os

client = ElevenLabs(api_key=os.environ.get('ELEVEN_API_KEY'))

try:
    audio = client.text_to_speech.convert(
        text='test',
        voice_id='9BWtsMINqrJLrRacOk9x',
        output_format='mp3_22050_32',
        model_id='eleven_turbo_v2'
    )
    list(audio)
    print('SUCCESS')
except Exception as e:
    print('ERROR:', e)
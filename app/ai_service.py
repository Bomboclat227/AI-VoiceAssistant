from openai import OpenAI
import os
import io

client = OpenAI(api_key=os.getenv("ПОКАЧТО НЕТ АПИ КЛЮЧА"))

def transcribe(audio_bytes):
    result = client.audio.transcriptions.create(
        model="gpt-4o-mini",
        file=("audio.wav", audio_bytes)
    )
    return result.text

def ask_ai(text):
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": text}]
    )
    return resp.choices[0].message["content"]

def tts(text):
    audio = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="alloy",
        input=text
    )
    return audio.read()

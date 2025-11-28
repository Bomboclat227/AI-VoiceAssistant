import sounddevice as sd
import soundfile as sf
import io

def record_audio(seconds=4):
    sr = 44100
    data = sd.rec(int(seconds * sr), samplerate=sr, channels=1)
    sd.wait()
    file = io.BytesIO()
    sf.write(file, data, sr, format='wav')
    file.seek(0)
    return file.read()

def play_audio(audio_bytes):
    file = io.BytesIO(audio_bytes)
    data, sr = sf.read(file, dtype='float32')
    sd.play(data, sr)
    sd.wait()
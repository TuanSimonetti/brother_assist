import pyaudio


def service_mic_audio_stream():
    p = pyaudio.PyAudio()
    return p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)


def service_mic_audio_stream_terminate():
    p = pyaudio.PyAudio()
    return p.terminate()
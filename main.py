import json

from src.service.service_ia_voice.service_ia_voice import service_ia_voice_chose_model, service_ia_voice_create_model
from src.service.service_system.service_system_check import service_check_path_in_system
from src.service.service_mic_audio.service_mic_audio import service_mic_audio_stream, service_mic_audio_stream_terminate


if __name__=="__main__":
    ia_voice_model_path, option_chased = service_ia_voice_chose_model()
    print(option_chased)

    # 1. Define o caminho da pasta do modelo de IA, que reconhece a voz
    service_check_path_in_system(path_model=ia_voice_model_path)
    print("Path do modelo de IA encontrado.")

    # 2. Carrega o modelo local, criando um model
    rec = service_ia_voice_create_model(model_path=ia_voice_model_path)
    print("Modelo IA de voz carregado.")

    # 3. Configura o microfone (PyAudio)
    stream = service_mic_audio_stream()
    stream.start_stream()
    print("Microfone e audio configurados e carregados.")

    try:
        while True:
            data = stream.read(4000, exception_on_overflow=False)
            if rec.AcceptWaveform(data):
                # Resultado final apos uma pausa na fala
                result = json.loads(rec.Result()).get("text")
                print(f"Comman: {result}")

            else:
                partial = rec.PartialResult()
    except KeyboardInterrupt:
        print("Finalizado...")
    finally:
        stream.stop_stream()
        stream.close()
        service_mic_audio_stream_terminate()
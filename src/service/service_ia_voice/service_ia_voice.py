from vosk import Model, KaldiRecognizer
from src.configs.config_envs.config_envs import bigger_model_path, small_model_path
from src.configs.config_system.config_check_system import config_check_system


def service_ia_voice_chose_model():
    total_ram_memory = float(config_check_system()["total_ram_memory"])
    if total_ram_memory >= 16:
        return bigger_model_path, "Foi identificado 16gb de memoria ram ou mais. Logo, configurei o bigger_model"
    else:
        return small_model_path, "Foi identificado 16gb de memoria ram ou mais. Logo, configurei o small_model"


def service_ia_voice_create_model(model_path):
    model = Model(model_path)
    return KaldiRecognizer(model, 16000)
from pathlib import Path

path_base = Path(__file__).resolve().parent.parent
bigger_model_path = f"{path_base}/ia_voice/vosk-model-pt-fb-v0.1.1-20220516_2113"
small_model_path = f"{path_base}/ia_voice/vosk-model-small-pt-0.3"
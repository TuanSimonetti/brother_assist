import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

path_base = Path(__file__).resolve().parent.parent
bigger_model_path = f"{path_base}/ia_voice/{os.environ['BIGGER_MODEL_PATH']}"
small_model_path = f"{path_base}/ia_voice/{os.environ['SMALL_MODEL_PATH']}"
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

path_base = Path(__file__).resolve().parent.parent
bigger_model_path = f"{path_base}/ia_voice/models/{os.environ['BIGGER_MODEL_PATH']}"
url_bigger_model = os.environ["URL_BIGGER_MODEL"]
small_model_path = f"{path_base}/ia_voice/models/{os.environ['SMALL_MODEL_PATH']}"
url_small_model = os.environ["URL_SMALL_MODEL"]
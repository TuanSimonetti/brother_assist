import urllib.request
import zipfile
from pathlib import Path

from src.configs.config_envs.config_envs import url_small_model, url_bigger_model, path_base, small_model_path, bigger_model_path
from src.configs.config_system.config_progress_bar import config_progress_bar


def config_donwload_models_and_unzip(ia_model):
    # Cria o caminho absoluto apontando para a pasta interna desejada
    path_models_to_save = Path(f"{path_base}/ia_voice/models/")
    path_to_save_small_model = Path(f"{small_model_path}.zip")
    path_to_save_bigger_model = Path(f"{bigger_model_path}.zip")

    # 2. Garantir que a arvore de diretorios exista enates do download
    if path_to_save_small_model.exists():
        return print("Modelo small ja instalado")
    elif path_to_save_bigger_model.exists():
        return print("Modelo bigger ja instalado")
    else:
        path_models_to_save.mkdir(parents=True, exist_ok=True)

    print(f"Iniciando o download do modelo {ia_model}")

    if ia_model == "small":
        try:
            urllib.request.urlretrieve(url_small_model, path_to_save_small_model, reporthook=config_progress_bar)
        except Exception as e:
            print(f"Erro ao realizar o download do modelo small: {e}")
        else:
            print("Download do modelo small concluido com sucesso")
            try:
                with zipfile.ZipFile(path_to_save_small_model, "r") as zip_ref:
                    zip_ref.extractall(path_to_save_small_model.parent)
            except Exception as e:
                print(f"Erro ao descompacar o modelo small: {e}")
            else:
                print("Arquivo do modelo Small desompacado com sucesso")
                try:
                    next(path_models_to_save.iterdir()).unlink()
                except Exception as e:
                    print(f"Erro ao tentar apagar o arquivo .zip do modelo Small: {e}")
                else:
                    print("Arquivo .zip do modelo small apagado com sucesso")
    elif ia_model == "bigger":
        try:
            urllib.request.urlretrieve(url_bigger_model, path_to_save_bigger_model, reporthook=config_progress_bar)
        except Exception as e:
            print(f"Erro ao realizar o dowload do modelo bigger: {e}")
        else:
            print("Download do modelo bigger concluido com sucesso")
            try:
                with zipfile.ZipFile(path_to_save_bigger_model, "r") as zip_ref:
                    zip_ref.extractall(path_to_save_bigger_model.parent)
            except Exception as e:
                print(f"Erro ao descompactar o modelo bigger: {e}")
            else:
                print("Arquivo do modelo Bigger desompacado com sucesso")
                try:
                    next(path_models_to_save.iterdir()).unlink()
                except Exception as e:
                    print(f"Erro ao tentar apagar o arquivo .zip do modelo Bigger: {e}")
                else:
                    print("Arquivo .zip do modelo Bigger apagado com sucesso")
    else:
        return "O nome do modelo nao bate com os parametros configurados"

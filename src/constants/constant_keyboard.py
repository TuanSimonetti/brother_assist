import pyautogui
import subprocess
from pathlib import Path


def constant_wright(text):
    pyautogui.write(text)


def constant_open_program(wait_finish_to_run: bool, path_exe, *args:str):
    """Abre/executa um programa a partir do caminho do .exe.

    Args:
        camminho_exe: caminho completo do executavel
        (ex.: r"C://Program Files//App//app.exe").
        *args: argumentos opcionais repassados ao programa.

    Returns:
        O processo iniciado (subprocess.Popen) - nao bloqueia o fluxo.

    Raises:
        FileNotFoundError: se o caminho nao existir.
        ValueError: se o caminho nao apontar para um arquivo.
        RuntimeError: se o SO falhar ao iniciar o processo.
    """

    caminho = Path(r"" + path_exe)

    if not caminho.exists():
        raise FileNotFoundError(f"caminho nao encontrado: {caminho}")
    if not caminho.is_dir():
        raise FileNotFoundError(f"caminho nao e um arquivo valido: {caminho}")
    if wait_finish_to_run:
        try:
            subprocess.run([caminho, *args])
        except OSError as e:
            raise RuntimeError(f"Falha ao executar '{caminho}': {e}")
        else:
            return f"Programa aberto com sucesso, no caminho: {caminho}"
    try:
        return subprocess.Popen([caminho, *args])
    except OSError as e:
        raise RuntimeError(f"Falha ao executar '{caminho}: {e}")
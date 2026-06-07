import os


def service_check_path_in_system(path_model):
    if not os.path.exists(path_model):
        print(f"Error: a pasta {path_model} nao foi encontrada!")
        exit(1)


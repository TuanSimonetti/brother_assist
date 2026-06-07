import platform
import psutil


def config_check_system():
    # 1. Identificar o Sistema Operacional
    os_system = platform.system()
    os_version = platform.release()
    os_architecture = platform.machine()

    # 2. Obter informações de Memória RAM (convertendo de Bytes para Gigabytes)
    ram_memory = psutil.virtual_memory()
    ram_total = ram_memory.total / (1024 ** 3)
    ram_memory_to_use = ram_memory.available / (1024 ** 3)

    response = {
        "os_system": os_system,
        "os_version": os_version,
        "os_architecture": os_architecture,
        "total_ram_memory": f"{ram_total:.2f}",
        "ram_memory_to_use": f"{ram_memory_to_use:.2f}"
    }

    return response
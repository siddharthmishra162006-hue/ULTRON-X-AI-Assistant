import platform
import psutil


def get_battery():
    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information is not available."

    return f"Battery is at {battery.percent:.0f} percent."


def get_ram():
    memory = psutil.virtual_memory()

    ram_gb = memory.total / (1024 ** 3)

    return f"You have {ram_gb:.1f} GB of RAM."


def get_cpu():
    cpu = platform.processor()

    if not cpu:
        cpu = "CPU information is not available."

    return f"Your processor is {cpu}."


def get_system():
    system = platform.system()
    version = platform.version()

    return f"You are running {system}. System version: {version}."


def get_system_info():
    return {
        "battery": get_battery(),
        "ram": get_ram(),
        "cpu": get_cpu(),
        "system": get_system()
    }
def get_battery_status():
    import psutil

    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information is not available."

    return f"Your battery is at {battery.percent:.0f} percent."


def get_ram_status():
    import psutil

    memory = psutil.virtual_memory()
    ram_gb = memory.total / (1024 ** 3)

    return f"You have {ram_gb:.1f} GB of RAM."


def get_cpu_status():
    import platform

    cpu = platform.processor()

    if not cpu:
        return "CPU information is not available."

    return f"Your processor is {cpu}."
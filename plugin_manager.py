from plugins.system_plugin import (
    get_battery_status,
    get_ram_status,
    get_cpu_status
)


PLUGINS = {
    "battery": get_battery_status,
    "ram": get_ram_status,
    "cpu": get_cpu_status
}


def run_plugin(plugin_name):
    plugin = PLUGINS.get(plugin_name.lower())

    if plugin is None:
        return "Sorry, this plugin was not found."

    try:
        return plugin()

    except Exception as error:
        print("Plugin Error:", error)
        return "Sorry, I could not execute that plugin."


def list_plugins():
    return list(PLUGINS.keys())
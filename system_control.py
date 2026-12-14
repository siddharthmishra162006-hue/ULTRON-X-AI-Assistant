from pycaw.pycaw import AudioUtilities


def get_volume_controller():
    devices = AudioUtilities.GetSpeakers()
    return devices.EndpointVolume


def volume_up():
    volume = get_volume_controller()

    current = volume.GetMasterVolumeLevelScalar()
    new_volume = min(current + 0.10, 1.0)

    volume.SetMasterVolumeLevelScalar(new_volume, None)

    return f"Volume is now {int(new_volume * 100)} percent."


def volume_down():
    volume = get_volume_controller()

    current = volume.GetMasterVolumeLevelScalar()
    new_volume = max(current - 0.10, 0.0)

    volume.SetMasterVolumeLevelScalar(new_volume, None)

    return f"Volume is now {int(new_volume * 100)} percent."


def mute_volume():
    volume = get_volume_controller()

    volume.SetMute(1, None)

    return "Volume muted."


def unmute_volume():
    volume = get_volume_controller()

    volume.SetMute(0, None)

    return "Volume unmuted."
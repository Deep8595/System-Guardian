import platform

def get_system_info():

    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "release": platform.release()
    }
import psutil

def get_cpu_temperature():

    temps = psutil.sensors_temperatures()

    if not temps:
        
        return None

    for name in temps:

        if temps[name]:

            return temps[name][0].current

    return None
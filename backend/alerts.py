def check_alerts(cpu, ram, disk):

    alerts= []
    
    if cpu > 90:

        alerts.append("CPU usage above 90%")

    if ram > 90:

        alerts.append("RAM usage above 90%")

    if disk > 95:

        alerts.append("Disk almost full")

    return alerts
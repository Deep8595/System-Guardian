import psutil

def get_disk_usage():
    
    disk = psutil.disk_usage("/")

    return {
        "percent": disk.percent,
        "used": round(disk.used / (1024**3),2),
        "total": round(disk.total / (1024**3),2)
    }
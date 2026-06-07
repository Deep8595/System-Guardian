import psutil

def get_memory_usage():
    
    memory = psutil.virtual_memory()

    return {
        "percent": memory.percent,
        "used": round(memory.used / (1024**3),2),
        "total": round(memory.total / (1024**3),2)
    }
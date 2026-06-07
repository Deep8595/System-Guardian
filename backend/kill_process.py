import psutil

def kill_process(pid):

    try:

        psutil.Process(pid).terminate()

        return True
    
    except Exception:

        return False
import psutil


def get_processes():

    processes = []

    for proc in psutil.process_iter(
        [
            
            "pid",
            "name",
            "cpu_percent",
            "memory_percent"
        ]
    ):

        try:

            processes.append(
                proc.info
            )

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            pass

    return processes
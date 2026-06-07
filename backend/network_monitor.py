import psutil
import time

previous = psutil.net_io_counters()
previous_time = time.time()


def get_network_usage():

    global previous
    global previous_time

    current = psutil.net_io_counters()
    current_time = time.time()

    elapsed = current_time - previous_time

    if elapsed <= 0:
        elapsed = 1

    upload_speed = (
        current.bytes_sent - previous.bytes_sent
    ) / elapsed

    download_speed = (
        current.bytes_recv - previous.bytes_recv
    ) / elapsed

    previous = current
    previous_time = current_time

    # Convert to KB/s
    upload_speed /= 1024
    download_speed /= 1024

    # Network status
    status = (
        "Connected"
        if psutil.net_if_stats()
        else "Disconnected"
    )

    return {
        "upload": round(upload_speed, 2),
        "download": round(download_speed, 2),

        "total_sent_mb": round(
            current.bytes_sent / (1024 * 1024),
            2
        ),

        "total_received_mb": round(
            current.bytes_recv / (1024 * 1024),
            2
        ),

        "total_sent_gb": round(
            current.bytes_sent / (1024 ** 3),
            2
        ),

        "total_received_gb": round(
            current.bytes_recv / (1024 ** 3),
            2
        ),

        "status": status
    }
import pandas as pd

from datetime import datetime

def save_reports(cpu, memory, disk, network):

    data =[{
        "Timestamp": datetime.now(),
        "CPU (%)": cpu,
        "RAM (%)": memory["percent"],
        "Disk (%)": disk["percent"],
        "Upload (MB)": network["sent"],
        "Download (MB)": network["recv"]
    }]

    df = pd.DataFrame(data)

    df.to_csv(
        "System_report.csv",
        index=False
    )
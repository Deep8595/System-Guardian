import sys

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QPalette, QColor
from plyer import notification

from frontend.main_window import MainWindow

from backend.cpu_monitor import get_cpu_usage
from backend.memory_monitor import get_memory_usage
from backend.disk_monitor import get_disk_usage
from backend.network_monitor import get_network_usage
from backend.alerts import check_alerts
from backend.report_generator import save_reports


app  = QApplication(sys.argv)

window = MainWindow()

def update_status():

    cpu = get_cpu_usage()

    memory = get_memory_usage()

    disk = get_disk_usage()

    network = get_network_usage()

    window.dashboard.cpu_label.setText(
        f"CPU Usage: {cpu}%"
    )

    window.dashboard.memory_label.setText(
        f"RAM: {memory['used']}GB / {memory['total']}GB ({memory['percent']}%)"
    )

    window.dashboard.disk_label.setText(
        f"Disk: {disk['used']}GB / {disk['total']}GB ({disk['percent']}%)"
    )

    # window.dashboard.network_label.setText(
    #     f"Upload: {network['upload']} KB/s Download: {network['download']} KB/s"
    # )

    alerts = check_alerts(
        cpu,
        memory['percent'],
        disk['percent']
    )

    app.setStyleSheet("""
        QWidget {
            background-color: #1e1e1e;
            color: white;
        }

        QTabWidget::pane {
            border: 1px solid #444;
        }

        QTabBar::tab {
            background: #2d2d2d;
            color: white;
            padding: 8px;
        }

        QTabBar::tab:selected {
            background: #0078d7;
        }

        QTableWidget {
            background: #252526;
            color: white;
            gridline-color: #444;
        }

        QHeaderView::section {
            background: #333;
            color: white;
        }

        QLabel {
            color: white;
        }
        """)

    def show_notification(message):
        notification.notify(
            title= "Health Monitor",
            message = "CPU usage above 90%",
            timeout=5
        )


timer = QTimer()

timer.timeout.connect(update_status)

timer.start(1000)

window.show()

sys.exit(app.exec())
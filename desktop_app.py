import webview
import threading
import os
import sys
import socket
import multiprocessing
from win10toast import ToastNotifier

toaster = ToastNotifier()

class API:
    def show_notification(self, title, body):
        """Expose notification function to JavaScript"""
        threading.Thread(
            target=lambda: toaster.show_toast(title, body, duration=5, threaded=True),
            daemon=True
        ).start()
        return True
    
def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

def start_django():
    if is_port_in_use(8000):
        print("Django server already running on port 8000")
        return

    print("Starting Django server...")

    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE",
        "fitnessDeZero.settings"
    )

    from django.core.management import execute_from_command_line

    execute_from_command_line([
        "manage.py",
        "runserver",
        "127.0.0.1:8000",
        "--noreload",
    ])

def main():
    django_thread = threading.Thread(
        target=start_django,
        daemon=True
    )
    django_thread.start()

    window = webview.create_window(
        title="Fitness De Zero",
        url="http://127.0.0.1:8000",
        width=450,
        height=900,
        resizable=True,
        min_size=(350, 600),
    )

    webview.start(debug=False)

if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()

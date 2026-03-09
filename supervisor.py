import subprocess
import time
import logging
import os
import signal
import sys

SERVICE_SCRIPT = "service.py"
PID_PATH = "run/service.pid"

CHECK_INTERVAL = 3
MAX_RESTARTS = 5
RESTART_WINDOW = 30

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/supervisor.log",
    level=logging.INFO,
    format="%(asctime)s [SUPERVISOR] %(message)s"
)

process = None
restart_times = []

def start_service():
    global process

    logging.info("Iniciando servicio...")
    process = subprocess.Popen(["python", SERVICE_SCRIPT])


def is_service_running():
    if process is None:
        return False
    return process.poll() is None


def restart_service():
    global restart_times

    now = time.time()
    restart_times.append(now)

    restart_times = [
        t for t in restart_times if now - t < RESTART_WINDOW
    ]

    if len(restart_times) > MAX_RESTARTS:
        logging.critical(
            "Demasiados reinicios en poco tiempo. Deteniendo supervisor."
        )
        shutdown(None, None)

    logging.warning("Servicio caído. Reiniciando...")
    start_service()


def shutdown(signal_received, frame):
    logging.info("Supervisor detenido")

    if process and is_service_running():
        process.terminate()

    sys.exit(0)


signal.signal(signal.SIGINT, shutdown)
signal.signal(signal.SIGTERM, shutdown)


def monitor():
    logging.info("Supervisor iniciado")

    start_service()

    while True:
        time.sleep(CHECK_INTERVAL)

        if not is_service_running():
            restart_service()


if __name__ == "__main__":
    monitor()
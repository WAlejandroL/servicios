import time
import random
import logging
import os
import signal
import sys

LOG_PATH = "logs/service.log"
PID_PATH = "run/service.pid"
COUNTER_PATH = "run/counter.txt"

SAVE_INTERVAL = 5
CRASH_PROBABILITY = 0.2

os.makedirs("logs", exist_ok=True)
os.makedirs("run", exist_ok=True)

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [SERVICE] %(message)s"
)

def write_pid():
    with open(PID_PATH, "w") as f:
        f.write(str(os.getpid()))

def load_counter():
    if os.path.exists(COUNTER_PATH):
        with open(COUNTER_PATH, "r") as f:
            content = f.read().strip()

            if content == "":
                return 0

            return int(content)

    return 0

def save_counter(value):
    with open(COUNTER_PATH, "w") as f:
        f.write(str(value))

def shutdown(signal_received, frame):
    logging.info("Servicio detenido correctamente")
    if os.path.exists(PID_PATH):
        os.remove(PID_PATH)
    sys.exit(0)

signal.signal(signal.SIGTERM, shutdown)
signal.signal(signal.SIGINT, shutdown)

def main():

    write_pid()

    counter = load_counter()

    logging.info(f"Servicio iniciado. Contador recuperado: {counter}")

    iterations_since_save = 0

    while True:

        time.sleep(1)

        counter += 1
        iterations_since_save += 1

        print("Contador:", counter)
        logging.info(f"Iteración: {counter}")

        # probabilidad de crash en cada iteración
        if random.random() < CRASH_PROBABILITY:
            logging.error("Crash simulado del servicio")
            raise Exception("Simulated crash")

        # checkpoint cada X iteraciones
        if iterations_since_save >= SAVE_INTERVAL:
            save_counter(counter)
            logging.info(f"Checkpoint guardado en: {counter}")
            iterations_since_save = 0

if __name__ == "__main__":
    main()
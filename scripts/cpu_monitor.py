import time
import psutil
import logging
import os

# Setup paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_FILE = os.path.join(BASE_DIR, "logs", "system.log")

# Logging setup
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Thresholds
CPU_THRESHOLD = 20  # %
CHECK_INTERVAL = 5  # seconds
IDLE_COUNT_LIMIT = 2  # number of checks before action

idle_count = 0

print("🧠 CPU Monitor started...")

while True:
    cpu = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu}%")

    if cpu < CPU_THRESHOLD:
        idle_count += 1
        logging.warning(f"Low CPU detected: {cpu}% (count={idle_count})")
    else:
        idle_count = 0

    # Trigger action if idle too long
    if idle_count >= IDLE_COUNT_LIMIT:
        print("⚠ System idle detected! Taking action...")
        logging.error("System idle too long — action triggered")

        # Simulated action
        print("🛑 (SIMULATION) Stopping system...")

        break  # stop script

    time.sleep(CHECK_INTERVAL)
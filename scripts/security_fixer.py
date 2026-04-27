import os
import logging

# Setup paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUCKET_FILE = os.path.join(BASE_DIR, "storage", "bucket.txt")
LOG_FILE = os.path.join(BASE_DIR, "logs", "system.log")

# Setup logging
# Ensure logs folder exists
os.makedirs(os.path.join(BASE_DIR, "logs"), exist_ok=True)
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def fix_security():
    try:
        logging.info("Checking bucket...")

        with open(BUCKET_FILE, "r") as f:
            data = f.read()

        if "public=true" in data:
            logging.warning("Public access detected! Fixing...")

            data = data.replace("public=true", "public=false")

            with open(BUCKET_FILE, "w") as f:
                f.write(data)

            logging.info("Bucket secured successfully")

        else:
            logging.info("Bucket already secure")

    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")
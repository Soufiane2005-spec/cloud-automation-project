import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from security_fixer import fix_security


# Get correct absolute path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WATCH_PATH = os.path.join(BASE_DIR, "storage")


class BucketEventHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if "bucket.txt" in event.src_path:
            print("\n📢 Change detected in bucket!")
            fix_security()


if __name__ == "__main__":

    print("Watching folder:", WATCH_PATH)

    event_handler = BucketEventHandler()
    observer = Observer()
    observer.schedule(event_handler, path=WATCH_PATH, recursive=False)

    print("👀 Watching for changes in storage/...")

    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("🛑 Stopped watching")

    observer.join()
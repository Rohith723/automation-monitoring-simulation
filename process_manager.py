import random
import time

class Process:
    def __init__(self, name):
        self.name = name
        self.status = "Running"
        self.restarts = 0

    def check_status(self):
        """Simulate random failures."""
        if random.random() < 0.2:  # 20% chance to fail
            self.status = "Stopped"
        return self.status

    def restart(self):
        """Restart process."""
        time.sleep(0.5)  # simulate restart time
        self.status = "Running"
        self.restarts += 1
        return self.status

# create some demo processes
def get_demo_processes():
    return [Process("Web Server"), Process("Database"), Process("Worker Service")]

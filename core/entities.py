import numpy as np
import random

# ==============================
# --- Basic Entities ---
# ==============================

class Task:
    def __init__(self, task_id: int):
        self.id = task_id
        self.data_size = random.uniform(1, 5) * 1e6  # 1–5 Mb
        self.cpu_cycles = random.uniform(50, 100)      # cycles per bit
        self.delay_deadline = random.uniform(0.3, 0.5)  # 300–500 ms
        self.max_energy = 2.0  # 2 Joules
        self.position = np.array([random.uniform(0, 1000), random.uniform(0, 1000)])


class UAV:
    def __init__(self, uav_id: int, frequency: float):
        self.id = uav_id
        self.frequency = frequency * 1e9
        self.position = np.array([random.uniform(200, 800), random.uniform(200, 800), 100])
        self.bandwidth = 20e6
        self.load = 0


class MECServer:
    def __init__(self, frequency: float):
        self.frequency = frequency * 1e9
        self.position = np.array([500, 500, 0])
        self.load = 0
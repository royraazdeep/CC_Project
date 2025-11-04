import numpy as np
from typing import List, Tuple, Dict

# Use relative import to get entities from the same 'core' folder
from .entities import Task, UAV, MECServer

# ==============================
# --- Simulator Core ---
# ==============================

class UAVMECSimulator:
    def __init__(self, num_uavs=5, mec_freq=10, uav_freq=1):
        self.num_uavs = num_uavs
        self.mec_freq = mec_freq
        self.uav_freq = uav_freq

        self.NOISE_POWER = 1e-9
        self.CHANNEL_GAIN_UNIT = 1e-4
        self.MAX_DISTANCE = 1500
        self.TRANSMISSION_RATE = 20e6

    def calculate_distance(self, pos1: np.ndarray, pos2: np.ndarray) -> float:
        return np.linalg.norm(pos1 - pos2)

    def calculate_channel_gain(self, distance: float) -> float:
        return self.CHANNEL_GAIN_UNIT / (distance ** 2 + 1)

    def calculate_upload_rate(self, bandwidth: float, power: float, channel_gain: float) -> float:
        snr = (power * channel_gain) / self.NOISE_POWER
        return bandwidth * np.log2(1 + snr)

    def calculate_uav_delay(self, task: Task, uav: UAV, load_factor: float = 1.0) -> Tuple[float, float]:
        task_pos_3d = np.append(task.position, 0)
        distance = self.calculate_distance(task_pos_3d, uav.position)

        if distance > self.MAX_DISTANCE:
            return float('inf'), float('inf')

        power = 0.5
        channel_gain = self.calculate_channel_gain(distance)
        upload_rate = self.calculate_upload_rate(uav.bandwidth, power, channel_gain)

        upload_delay = task.data_size / upload_rate
        exec_delay = (task.data_size * task.cpu_cycles) / (uav.frequency / load_factor)
        download_delay = (task.data_size * 0.1) / upload_rate

        total_delay = upload_delay + exec_delay + download_delay
        energy = power * total_delay
        return total_delay, energy

    def calculate_mec_delay(self, task: Task, mec: MECServer, load_factor: float = 1.0) -> Tuple[float, float]:
        power = 0.8
        upload_rate = self.TRANSMISSION_RATE
        upload_delay = task.data_size / upload_rate
        exec_delay = (task.data_size * task.cpu_cycles) / (mec.frequency / load_factor)
        download_delay = (task.data_size * 0.1) / upload_rate

        total_delay = upload_delay + exec_delay + download_delay
        energy = power * total_delay
        return total_delay, energy

    def calculate_load_factors(self, assignments: List[int], num_uavs: int) -> Dict[int, float]:
        load_count = {i: 0 for i in range(num_uavs + 1)}
        for node in assignments:
            load_count[node] += 1

        load_factors = {}
        for node, count in load_count.items():
            max_capacity = 15 if node < num_uavs else 50
            load_factors[node] = 1.0 + (count / max_capacity) * 0.5
        return load_factors

    def evaluate_solution(self, tasks: List[Task], uavs: List[UAV], mec: MECServer, assignments: List[int]) -> Dict:
        total_delay, total_energy, violations = 0, 0, 0
        load_factors = self.calculate_load_factors(assignments, len(uavs))

        for task, node in zip(tasks, assignments):
            if node < len(uavs):
                delay, energy = self.calculate_uav_delay(task, uavs[node], load_factors[node])
            else:
                delay, energy = self.calculate_mec_delay(task, mec, load_factors[node])

            if not np.isfinite(delay) or not np.isfinite(energy):
                delay, energy = float('inf'), float('inf')

            total_delay += delay
            total_energy += energy

            if delay > task.delay_deadline or energy > task.max_energy:
                violations += 1

        success_rate = ((len(tasks) - violations) / len(tasks)) * 100
        return {
            'avg_delay': total_delay / len(tasks),
            'avg_energy': total_energy / len(tasks),
            'success_rate': success_rate
        }
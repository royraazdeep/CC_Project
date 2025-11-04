import numpy as np
import random
from typing import List, Dict

# Assumes main.py is run from the root directory
from core.entities import Task, UAV, MECServer
from core.simulator import UAVMECSimulator

def run_aco(simulator: UAVMECSimulator, tasks: List[Task], uavs: List[UAV], mec: MECServer, num_iterations=20, num_ants=10) -> Dict:
    num_nodes = len(uavs) + 1
    num_tasks = len(tasks)
    pheromones = np.ones((num_tasks, num_nodes))
    best_solution, best_fitness = None, float('inf')

    for _ in range(num_iterations):
        for _ in range(num_ants):
            assignments = []
            for task_idx, task in enumerate(tasks):
                heuristic = []
                for node in range(num_nodes):
                    if node < len(uavs):
                        delay, _ = simulator.calculate_uav_delay(task, uavs[node])
                    else:
                        delay, _ = simulator.calculate_mec_delay(task, mec)
                    heuristic.append(1.0 / (delay + 1e-6))
                heuristic = np.array(heuristic)
                prob = pheromones[task_idx] * heuristic
                prob /= prob.sum()
                node = np.random.choice(num_nodes, p=prob)
                assignments.append(node)

            result = simulator.evaluate_solution(tasks, uavs, mec, assignments)
            fitness = result['avg_delay'] + (100 - result['success_rate']) * 0.01
            if fitness < best_fitness:
                best_fitness, best_solution = fitness, assignments
    return simulator.evaluate_solution(tasks, uavs, mec, best_solution)
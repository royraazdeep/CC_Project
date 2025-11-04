import numpy as np
import random
from typing import List, Dict

# Assumes main.py is run from the root directory
from core.entities import Task, UAV, MECServer
from core.simulator import UAVMECSimulator

def run_pso(simulator: UAVMECSimulator, tasks: List[Task], uavs: List[UAV], mec: MECServer, num_iterations=20, num_particles=10) -> Dict:
    num_nodes = len(uavs) + 1
    num_tasks = len(tasks)
    particles = [{'position': np.random.randint(0, num_nodes, num_tasks),
                  'velocity': np.random.uniform(-1, 1, num_tasks),
                  'best_fitness': float('inf')} for _ in range(num_particles)]
    global_best = None
    global_best_fitness = float('inf')

    for _ in range(num_iterations):
        for p in particles:
            result = simulator.evaluate_solution(tasks, uavs, mec, p['position'].tolist())
            fitness = result['avg_delay'] + (100 - result['success_rate']) * 0.01
            if fitness < p['best_fitness']:
                p['best_fitness'] = fitness
                p['best_position'] = p['position'].copy()
            if fitness < global_best_fitness:
                global_best_fitness = fitness
                global_best = p['position'].copy()

        for p in particles:
            r1, r2 = np.random.rand(num_tasks), np.random.rand(num_tasks)
            p['velocity'] = 0.5 * p['velocity'] + 1.5 * r1 * (p['best_position'] - p['position']) + \
                            1.5 * r2 * (global_best - p['position'])
            p['position'] = np.clip(p['position'] + p['velocity'], 0, num_nodes - 1).astype(int)
    return simulator.evaluate_solution(tasks, uavs, mec, global_best.tolist())
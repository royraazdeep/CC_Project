import numpy as np
import random
from typing import List, Dict

# Assumes main.py is run from the root directory
from core.entities import Task, UAV, MECServer
from core.simulator import UAVMECSimulator

def run_ga(simulator: UAVMECSimulator, tasks: List[Task], uavs: List[UAV], mec: MECServer, num_iterations=20, population_size=10) -> Dict:
    num_nodes = len(uavs) + 1
    num_tasks = len(tasks)
    population = [np.random.randint(0, num_nodes, num_tasks) for _ in range(population_size)]
    best, best_fit = None, float('inf')

    for _ in range(num_iterations):
        fitnesses = []
        for chrom in population:
            res = simulator.evaluate_solution(tasks, uavs, mec, chrom.tolist())
            fit = res['avg_delay'] + (100 - res['success_rate']) * 0.01
            fitnesses.append(fit)
            if fit < best_fit:
                best_fit, best = fit, chrom.copy()

        # Simple crossover and mutation
        new_pop = [best.copy()]
        while len(new_pop) < population_size:
            p1, p2 = random.sample(population, 2)
            cut = random.randint(1, num_tasks - 1)
            child = np.concatenate([p1[:cut], p2[cut:]])
            if random.random() < 0.1:
                idx = random.randint(0, num_tasks - 1)
                child[idx] = random.randint(0, num_nodes - 1)
            new_pop.append(child)
        population = new_pop
    return simulator.evaluate_solution(tasks, uavs, mec, best.tolist())
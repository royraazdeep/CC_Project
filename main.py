import numpy as np
import random

# Imports updated for the new folder structure
from core.entities import Task, UAV, MECServer
from core.simulator import UAVMECSimulator
from plotter.graph_plotter import plot_results
from algorithms.aco import run_aco
from algorithms.pso import run_pso
from algorithms.ga import run_ga

# ==============================
# --- Experiment ---
# ==============================

def run_experiment(num_uavs=5, mec_freq=10, uav_freq=1, num_runs=2):
    # Initialize the simulator once
    simulator = UAVMECSimulator(num_uavs, mec_freq, uav_freq)
    user_counts = [10, 20, 30, 40, 50, 60, 70, 80]

    results = {'users': user_counts,
               'aco_delay': [], 'pso_delay': [], 'ga_delay': [],
               'aco_energy': [], 'pso_energy': [], 'ga_energy': [],
               'aco_success': [], 'pso_success': [], 'ga_success': []}

    for num_users in user_counts:
        print(f"Running simulation for {num_users} users...")
        aco_delays, pso_delays, ga_delays = [], [], []
        aco_success, pso_success, ga_success = [], [], []
        aco_energy, pso_energy, ga_energy = [], [], []

        for run in range(num_runs):
            np.random.seed(42 + run)
            random.seed(42 + run)
            tasks = [Task(i) for i in range(num_users)]
            uavs = [UAV(i, uav_freq) for i in range(num_uavs)]
            mec = MECServer(mec_freq)

            # Pass the simulator object to the algorithms
            aco = run_aco(simulator, tasks, uavs, mec)
            pso = run_pso(simulator, tasks, uavs, mec)
            ga = run_ga(simulator, tasks, uavs, mec)

            aco_delays.append(aco['avg_delay'] * 1000)
            pso_delays.append(pso['avg_delay'] * 1000)
            ga_delays.append(ga['avg_delay'] * 1000)
            aco_energy.append(aco['avg_energy'])
            pso_energy.append(pso['avg_energy'])
            ga_energy.append(ga['avg_energy'])
            aco_success.append(aco['success_rate'])
            pso_success.append(pso['success_rate'])
            ga_success.append(ga['success_rate'])

        results['aco_delay'].append(np.mean(aco_delays))
        results['pso_delay'].append(np.mean(pso_delays))
        results['ga_delay'].append(np.mean(ga_delays))
        results['aco_energy'].append(np.mean(aco_energy))
        results['pso_energy'].append(np.mean(pso_energy))
        results['ga_energy'].append(np.mean(ga_energy))
        results['aco_success'].append(np.mean(aco_success))
        results['pso_success'].append(np.mean(pso_success))
        results['ga_success'].append(np.mean(ga_success))
    return results


# ==============================
# --- Run Experiment ---
# ==============================

if __name__ == "__main__":
    # You can adjust parameters here
    final_results = run_experiment(num_uavs=5, mec_freq=10, uav_freq=1, num_runs=2)
    plot_results(final_results)
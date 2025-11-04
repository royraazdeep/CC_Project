import matplotlib.pyplot as plt

def plot_results(results):
    fig, axes = plt.subplots(1, 3, figsize=(20, 6))
    users = results['users']
    algos = ['aco', 'pso', 'ga']
    colors = {'aco': '#1f77b4', 'pso': '#ff7f0e', 'ga': '#2ca02c'}
    labels = {'aco': 'ACO', 'pso': 'PSO', 'ga': 'GA'}
    markers = {'aco': 'o', 'pso': 's', 'ga': '^'}

    # Delay
    for a in algos:
        axes[0].plot(users, results[f'{a}_delay'], marker=markers[a], color=colors[a], label=labels[a])
    axes[0].set_title("Average Delay (ms)")
    axes[0].set_xlabel("Users")
    axes[0].set_ylabel("Delay (ms)")
    axes[0].legend()
    axes[0].grid(True, linestyle='--', alpha=0.5)

    # Energy
    for a in algos:
        axes[1].plot(users, results[f'{a}_energy'], marker=markers[a], color=colors[a], label=labels[a])
    axes[1].set_title("Average Energy (J)")
    axes[1].set_xlabel("Users")
    axes[1].set_ylabel("Energy (J)")
    axes[1].legend()
    axes[1].grid(True, linestyle='--', alpha=0.5)

    # Success
    for a in algos:
        axes[2].plot(users, results[f'{a}_success'], marker=markers[a], color=colors[a], label=labels[a])
    axes[2].set_title("Success Rate (%)")
    axes[2].set_xlabel("Users")
    axes[2].set_ylabel("Success Rate (%)")
    axes[2].set_ylim([0, 105])
    axes[2].legend()
    axes[2].grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    # Save the figure in the current directory
    plt.savefig("output/uav_mec_comparison.png", dpi=300)
    plt.close()
    print("\nSimulation complete. Plot saved as 'uav_mec_comparison.png'")
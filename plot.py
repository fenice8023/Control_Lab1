import matplotlib.pyplot as plt

def plot_results(states, controls):
    states = list(states)
    controls = list(controls)

    plt.figure()
    
    # States
    plt.subplot(2, 1, 1)
    for i in range(len(states[0])):
        plt.plot([x[i] for x in states], label=f"x{i}")
    plt.legend()
    plt.title("States")

    # Controls
    plt.subplot(2, 1, 2)
    for i in range(len(controls[0])):
        plt.plot([u[i] for u in controls], label=f"u{i}")
    plt.legend()
    plt.title("Control Input")

    plt.tight_layout()
    plt.show()
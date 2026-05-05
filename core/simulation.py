import numpy as np
import matplotlib.pyplot as plt
import os
import csv
from core.physics import magnetic_field_on_axis

def run_simulation(I=10, R=0.1):
    z = np.linspace(-0.5, 0.5, 200)
    B = magnetic_field_on_axis(I, R, z)
    return z, B

def plot_results(z, B, title="Magnetic Field"):
    os.makedirs("results", exist_ok=True)
    filename = title.replace(" ", "_") + ".png"

    plt.figure()
    plt.plot(z, B)
    plt.xlabel("Position (m)")
    plt.ylabel("Magnetic Field (T)")
    plt.title(title)
    plt.grid()

    plt.savefig(f"results/{filename}")
    plt.close()

def generate_2d_field(I=10, R=0.1):
    x = np.linspace(-0.5, 0.5, 100)
    z = np.linspace(-0.5, 0.5, 100)
    X, Z = np.meshgrid(x, z)

    B = magnetic_field_on_axis(I, R, np.sqrt(X**2 + Z**2))

    os.makedirs("results", exist_ok=True)

    plt.figure()
    plt.contourf(X, Z, B)
    plt.colorbar(label="Magnetic Field (T)")
    plt.title("2D Magnetic Field Heatmap")

    plt.savefig("results/heatmap.png")
    plt.close()

def export_to_csv(z, B, filename="results/output.csv"):
    os.makedirs("results", exist_ok=True)

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["z_position", "magnetic_field"])
        for zi, Bi in zip(z, B):
            writer.writerow([zi, Bi])
import numpy as np

MU0 = 4 * np.pi * 1e-7

def magnetic_field_on_axis(I, R, z):
    return (MU0 * I * R**2) / (2 * (R**2 + z**2)**(3/2))
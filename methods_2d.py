import numpy as np


def stretch(x: np.ndarray, a: float, b: float):
    transformation_matrix = np.array([
        [a, 0],
        [0, b]
    ])

    print(f"Stretch: {transformation_matrix}")

    return x @ transformation_matrix

def shear(x: np.ndarray, a: float, b: float):
    transformation_matrix = np.array([
        [1, a],
        [b, 1]
    ])

    print(f"Shear: {transformation_matrix}")

    return x @ transformation_matrix

def reflection(x: np.ndarray, a: float, b: float):
    transformation_matrix = np.array([
        [a**2-b**2, 2*a*b],
        [2*a*b, b**2-a**2]
    ]) * (1/(a**2+b**2))

    print(f"Reflection: {transformation_matrix}")

    return x @ transformation_matrix

def rotation(x: np.ndarray, theta: float):
    transformation_matrix = np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta), np.cos(theta)]
    ])

    print(f"Rotation: {transformation_matrix}")

    return x @ transformation_matrix



















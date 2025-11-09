import numpy as np

def rotation_xy(x: np.ndarray, theta: float):
    transformation_matrix = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1],
    ])

    print(f"Rotation XY: {transformation_matrix}")

    return x @ transformation_matrix

def rotation_yz(x: np.ndarray, theta: float):
    transformation_matrix = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)],
    ])

    print(f"Rotation YZ: {transformation_matrix}")

    return x @ transformation_matrix

def rotation_xz(x: np.ndarray, theta: float):
    transformation_matrix = np.array([
        [np.cos(theta), 0, -np.sin(theta)],
        [0, 1, 0],
        [np.sin(theta), 0, np.cos(theta)],
    ])

    print(f"Rotation XZ: {transformation_matrix}")

    return x @ transformation_matrix
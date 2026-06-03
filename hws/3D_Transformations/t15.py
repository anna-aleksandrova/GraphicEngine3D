import numpy as np

from engine.scene.AnimatedScene import AnimatedScene


def decompose_affine_matrix(matrix):
    M = np.array(matrix, dtype=float)

    translation = M[:3, 3]

    A = M[:3, :3]

    sx = np.linalg.norm(A[:, 0])
    sy = np.linalg.norm(A[:, 1])
    sz = np.linalg.norm(A[:, 2])
    scale = np.array([sx, sy, sz])

    R = A / scale

    trace_R = np.trace(R)
    cos_theta = np.clip((trace_R - 1) / 2.0, -1.0, 1.0)
    angle_rad = np.arccos(cos_theta)
    angle_deg = np.degrees(angle_rad)

    sin_theta = np.sin(angle_rad)
    if np.isclose(sin_theta, 0.0):
        axis = np.array([0.0, 0.0, 0.0])
    else:
        ux = (R[2, 1] - R[1, 2]) / (2 * sin_theta)
        uy = (R[0, 2] - R[2, 0]) / (2 * sin_theta)
        uz = (R[1, 0] - R[0, 1]) / (2 * sin_theta)
        axis = np.array([ux, uy, uz])
        axis = axis / np.linalg.norm(axis)

    return {
        "translation": np.round(translation, 3),
        "scale": np.round(scale, 3),
        "angle_deg": np.round(angle_deg, 3),
        "axis": np.round(axis, 3)
    }


M_final = [
    [0, 0, 2, -4],
    [0, 2, 0, 3],
    [-2, 0, 0, 1],
    [0, 0, 0, 1]
]

if __name__ == "__main__":
    result = decompose_affine_matrix(M_final)
    print(f"Масштаб: {result['scale']}")
    print(f"Кут обертання: {result['angle_deg']}°")
    print(f"Вісь обертання: {result['axis']}")
    print(f"Вектор перенесення: {result['translation']}")
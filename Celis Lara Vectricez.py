import numpy as np

def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto 3D alrededor del eje X un ángulo dado.

    Parameters:
    x (float): Coordenada X del punto.
    y (float): Coordenada Y del punto.
    z (float): Coordenada Z del punto.
    theta (float): Ángulo de rotación en radianes.

    Returns:
    np.ndarray: Vector rotado como numpy array.
    """
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta),  np.cos(theta)]
    ])
    return R @ p


def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto 3D alrededor del eje Y un ángulo dado.

    Parameters:
    x (float): Coordenada X del punto.
    y (float): Coordenada Y del punto.
    z (float): Coordenada Z del punto.
    theta (float): Ángulo de rotación en radianes.

    Returns:
    np.ndarray: Vector rotado como numpy array.
    """
    p = np.array([x, y, z])
    R = np.array([
        [ np.cos(theta), 0, np.sin(theta)],
        [ 0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ p


def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto 3D alrededor del eje Z un ángulo dado.

    Parameters:
    x (float): Coordenada X del punto.
    y (float): Coordenada Y del punto.
    z (float): Coordenada Z del punto.
    theta (float): Ángulo de rotación en radianes.

    Returns:
    np.ndarray: Vector rotado como numpy array.
    """
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R @ p


def rotar(x: float, y: float, z: float, theta: float, eje: str) -> np.ndarray:
    """
    Rota un punto 3D alrededor de un eje específico (X, Y o Z).

    Parameters:
    x (float): Coordenada X del punto.
    y (float): Coordenada Y del punto.
    z (float): Coordenada Z del punto.
    theta (float): Ángulo de rotación en radianes.
    eje (str): Eje de rotación, puede ser 'x', 'y' o 'z'.

    Returns:
    np.ndarray: Vector rotado como numpy array.
    """
    eje = eje.lower()
    if eje == 'x':
        return rot_x(x, y, z, theta)
    elif eje == 'y':
        return rot_y(x, y, z, theta)
    elif eje == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("Eje no válido. Usa 'x', 'y' o 'z'.")

p_rotado = rotar(1, 0, 0, np.pi/2, 'z')
print(p_rotado)
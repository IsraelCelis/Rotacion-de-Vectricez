import numpy as np

def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    '''
    Rota un punto 3D alrededor del eje X un ángulo dado.

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado como numpy array.
    '''
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta),  np.cos(theta)]
    ])
    return R @ p


def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    '''
    Rota un punto 3D alrededor del eje Y un ángulo dado.

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado como numpy array.
    '''
    p = np.array([x, y, z])
    R = np.array([
        [ np.cos(theta), 0, np.sin(theta)],
        [ 0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ p


def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    '''
    Rota un punto 3D alrededor del eje Z un ángulo dado.

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado como numpy array.
    '''
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R @ p


def rotar(x: float, y: float, z: float, theta: float, axis: str) -> np.ndarray:
    '''
    Rota un punto 3D alrededor de un eje específico (X, Y o Z).

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.
        axis (string): eje de rotación; puede ser 'x', 'y' o 'z'.

    Returns:
        np.ndarray: vector rotado como numpy array.
    '''
    axis = axis.lower()
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("Eje no válido. Usa 'x', 'y' o 'z'.")
    
p_rotado = rotar(2, 5, 2, np.pi/2, 'z')
print(p_rotado) 

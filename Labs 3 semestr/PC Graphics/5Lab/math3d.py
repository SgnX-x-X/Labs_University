import math


class Point3D:
    """Точка в трехмерном пространстве (x, y, z)."""
    __slots__ = ('x', 'y', 'z')

    def __init__(self, x: float = 0.0, y: float = 0.0, z: float = 0.0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    def to_homogeneous(self) -> list[float]:
        """Однородные координаты точки [x, y, z, 1]."""
        return [self.x, self.y, self.z, 1.0]

    def copy(self) -> 'Point3D':
        return Point3D(self.x, self.y, self.z)

    def __repr__(self):
        return f"Point3D({self.x:.3f}, {self.y:.3f}, {self.z:.3f})"


class Vector3D:
    """Трехмерный вектор для расчета нормалей и освещения."""
    __slots__ = ('x', 'y', 'z')

    def __init__(self, x: float = 0.0, y: float = 0.0, z: float = 0.0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    @classmethod
    def from_points(cls, p1: Point3D, p2: Point3D) -> 'Vector3D':
        """Вектор p2 - p1."""
        return cls(p2.x - p1.x, p2.y - p1.y, p2.z - p1.z)

    def length(self) -> float:
        """Длина вектора."""
        return math.sqrt(self.x * self.x + self.y * self.y + self.z * self.z)

    def normalize(self) -> 'Vector3D':
        """Приведение вектора к единичной длине."""
        l = self.length()
        if l < 1e-9:
            return Vector3D(0.0, 0.0, 1.0)
        return Vector3D(self.x / l, self.y / l, self.z / l)

    def dot(self, other: 'Vector3D') -> float:
        """Скалярное произведение векторов."""
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other: 'Vector3D') -> 'Vector3D':
        """Векторное произведение векторов."""
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )


def identity_matrix() -> list[list[float]]:
    """Единичная матрица 4x4."""
    return [
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ]


def matrix_multiply(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    """Перемножение двух матриц 4x4."""
    res = [[0.0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            s = 0.0
            for k in range(4):
                s += a[i][k] * b[k][j]
            res[i][j] = s
    return res


def create_translation_matrix(dx: float, dy: float, dz: float) -> list[list[float]]:
    """Матрица перемещения T(dx, dy, dz)."""
    return [
        [1.0, 0.0, 0.0, float(dx)],
        [0.0, 1.0, 0.0, float(dy)],
        [0.0, 0.0, 1.0, float(dz)],
        [0.0, 0.0, 0.0, 1.0]
    ]


def create_scaling_matrix(sx: float, sy: float, sz: float) -> list[list[float]]:
    """Матрица масштабирования S(sx, sy, sz)."""
    return [
        [float(sx), 0.0,       0.0,       0.0],
        [0.0,       float(sy), 0.0,       0.0],
        [0.0,       0.0,       float(sz), 0.0],
        [0.0,       0.0,       0.0,       1.0]
    ]


def create_rotation_x_matrix(angle_rad: float) -> list[list[float]]:
    """Матрица вращения вокруг оси X."""
    c = math.cos(angle_rad)
    s = math.sin(angle_rad)
    return [
        [1.0, 0.0,  0.0, 0.0],
        [0.0,   c,   -s, 0.0],
        [0.0,   s,    c, 0.0],
        [0.0, 0.0,  0.0, 1.0]
    ]


def create_rotation_y_matrix(angle_rad: float) -> list[list[float]]:
    """Матрица вращения вокруг оси Y."""
    c = math.cos(angle_rad)
    s = math.sin(angle_rad)
    return [
        [  c, 0.0,  s, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [ -s, 0.0,  c, 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ]


def create_rotation_z_matrix(angle_rad: float) -> list[list[float]]:
    """Матрица вращения вокруг оси Z."""
    c = math.cos(angle_rad)
    s = math.sin(angle_rad)
    return [
        [  c,  -s, 0.0, 0.0],
        [  s,   c, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ]


def build_transform_matrix(
    dx: float, dy: float, dz: float,
    angle_x_rad: float, angle_y_rad: float, angle_z_rad: float,
    sx: float, sy: float, sz: float
) -> list[list[float]]:
    """Построение результирующей матрицы: M = T * Rz * Ry * Rx * S."""
    mat_s = create_scaling_matrix(sx, sy, sz)
    mat_rx = create_rotation_x_matrix(angle_x_rad)
    mat_ry = create_rotation_y_matrix(angle_y_rad)
    mat_rz = create_rotation_z_matrix(angle_z_rad)
    mat_t = create_translation_matrix(dx, dy, dz)

    m = matrix_multiply(mat_rx, mat_s)
    m = matrix_multiply(mat_ry, m)
    m = matrix_multiply(mat_rz, m)
    m = matrix_multiply(mat_t, m)
    return m


def transform_point(mat: list[list[float]], pt: Point3D) -> Point3D:
    """Применение матрицы 4x4 к точке Point3D."""
    x, y, z = pt.x, pt.y, pt.z
    nx = mat[0][0] * x + mat[0][1] * y + mat[0][2] * z + mat[0][3]
    ny = mat[1][0] * x + mat[1][1] * y + mat[1][2] * z + mat[1][3]
    nz = mat[2][0] * x + mat[2][1] * y + mat[2][2] * z + mat[2][3]
    nw = mat[3][0] * x + mat[3][1] * y + mat[3][2] * z + mat[3][3]

    if abs(nw - 1.0) > 1e-6 and abs(nw) > 1e-9:
        nx /= nw
        ny /= nw
        nz /= nw

    return Point3D(nx, ny, nz)


def format_matrix_str(mat: list[list[float]]) -> str:
    """Форматирование матрицы 4x4 в строку."""
    lines = []
    for row in mat:
        formatted_row = "  ".join(f"{val:7.2f}" for val in row)
        lines.append(f"[ {formatted_row} ]")
    return "\n".join(lines)

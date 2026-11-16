import math
from math3d import Point3D


class Polygon3D:
    """Грань поверхности со списком индексов вершин и базовым цветом."""
    __slots__ = ('vertex_indices', 'base_color')

    def __init__(self, vertex_indices: list[int], base_color: str = "#4FC3F7"):
        self.vertex_indices = vertex_indices
        self.base_color = base_color


class SurfaceMesh:
    """Полигональная сетка (вершины, ребра, полигоны)."""
    def __init__(self):
        self.vertices: list[Point3D] = []
        self.edges: list[tuple[int, int]] = []
        self.polygons: list[Polygon3D] = []

    def get_vertex_count(self) -> int:
        return len(self.vertices)

    def get_edge_count(self) -> int:
        return len(self.edges)

    def get_polygon_count(self) -> int:
        return len(self.polygons)


def calculate_teardrop_point(alpha: float, beta: float, R: float) -> Point3D:
    """Вычисление точки (x, y, z) поверхности 'Капля_1' по параметрам alpha и beta."""
    pi_over_3 = math.pi / 3.0

    if alpha <= pi_over_3:
        denom = math.cos(pi_over_3 - alpha)
        if abs(denom) < 1e-9:
            denom = 1e-9
        z = R * math.cos(alpha) / denom
    else:
        z = R * math.cos(alpha)

    sin_a = math.sin(alpha)
    x = R * sin_a * math.cos(beta)
    y = R * sin_a * math.sin(beta)
    return Point3D(x, y, z)


def build_teardrop_surface(
    R: float = 120.0,
    n_alpha: int = 24,
    n_beta: int = 36,
    center_mesh: bool = True,
    color_top: tuple[int, int, int] = (64, 196, 255),
    color_bottom: tuple[int, int, int] = (21, 101, 192)
) -> SurfaceMesh:
    """Построение полигональной сетки поверхности 'Капля_1'."""
    mesh = SurfaceMesh()
    d_alpha = math.pi / float(n_alpha)
    d_beta = (2.0 * math.pi) / float(n_beta)
    z_offset = (0.5 * R) if center_mesh else 0.0

    # 1. Вершины
    for i in range(n_alpha + 1):
        alpha = i * d_alpha
        if i == n_alpha:
            alpha = math.pi

        for j in range(n_beta):
            beta = j * d_beta
            pt = calculate_teardrop_point(alpha, beta, R)
            if center_mesh:
                pt.z -= z_offset
            mesh.vertices.append(pt)

    def get_index(row: int, col: int) -> int:
        return row * n_beta + (col % n_beta)

    # 2. Ребра
    edge_set = set()
    for i in range(n_alpha + 1):
        for j in range(n_beta):
            v_curr = get_index(i, j)
            if i > 0 and i < n_alpha:
                edge_set.add(tuple(sorted((v_curr, get_index(i, j + 1)))))
            if i < n_alpha:
                edge_set.add(tuple(sorted((v_curr, get_index(i + 1, j)))))
    mesh.edges = list(edge_set)

    # 3. Полигоны
    for i in range(n_alpha):
        t_color = i / float(n_alpha)
        r_col = int(color_top[0] * (1.0 - t_color) + color_bottom[0] * t_color)
        g_col = int(color_top[1] * (1.0 - t_color) + color_bottom[1] * t_color)
        b_col = int(color_top[2] * (1.0 - t_color) + color_bottom[2] * t_color)
        hex_color = f"#{r_col:02x}{g_col:02x}{b_col:02x}"

        for j in range(n_beta):
            v00 = get_index(i, j)
            v01 = get_index(i, j + 1)
            v11 = get_index(i + 1, j + 1)
            v10 = get_index(i + 1, j)

            if i == 0:
                mesh.polygons.append(Polygon3D([v00, v11, v10], hex_color))
            elif i == n_alpha - 1:
                mesh.polygons.append(Polygon3D([v00, v01, v10], hex_color))
            else:
                mesh.polygons.append(Polygon3D([v00, v01, v11, v10], hex_color))

    return mesh

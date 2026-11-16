import tkinter as tk
from math3d import Point3D, Vector3D, transform_point
from surface import SurfaceMesh


class RenderConfig:
    """Параметры отрисовки сцены."""
    def __init__(self):
        self.mode = "polygons_wire"
        self.projection_type = "perspective"
        self.enable_lighting = True
        self.backface_culling = False
        self.point_size = 3
        self.wireframe_color = "#4FC3F7"
        self.point_color = "#00E5FF"
        self.bg_color = "#1E1E24"
        self.camera_distance = 600.0


def project_point_3d_to_2d(
    pt: Point3D,
    width: float,
    height: float,
    projection_type: str = "perspective",
    cam_dist: float = 600.0
) -> tuple[float, float, float]:
    """Проекция точки 3D (x, y, z) в экранные координаты (sx, sy, sz)."""
    cx = width / 2.0
    cy = height / 2.0

    if projection_type == "perspective":
        denom = max(1.0, cam_dist - pt.z)
        factor = cam_dist / denom
        sx = cx + pt.x * factor
        sy = cy - pt.y * factor
    else:
        sx = cx + pt.x
        sy = cy - pt.y

    return sx, sy, pt.z


def hex_to_rgb(hex_str: str) -> tuple[int, int, int]:
    """Преобразование цвета HEX в (R, G, B)."""
    h = hex_str.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Преобразование (R, G, B) в строку HEX."""
    r = max(0, min(255, int(r)))
    g = max(0, min(255, int(g)))
    b = max(0, min(255, int(b)))
    return f"#{r:02x}{g:02x}{b:02x}"


def calculate_shaded_color(
    base_hex: str,
    normal: Vector3D,
    light_dir: Vector3D,
    ambient: float = 0.25,
    diffuse: float = 0.75
) -> str:
    """Расчет диффузного цвета грани по закону Ламберта."""
    dot = normal.dot(light_dir)
    intensity = max(0.0, min(1.0, ambient + diffuse * max(0.0, dot)))
    r, g, b = hex_to_rgb(base_hex)
    return rgb_to_hex(r * intensity, g * intensity, b * intensity)


def render_scene(
    canvas: tk.Canvas,
    mesh: SurfaceMesh,
    transform_matrix: list[list[float]],
    config: RenderConfig
):
    """Отрисовка 3D объекта на Tkinter Canvas (точки, линии, полигоны)."""
    canvas.delete("all")

    width = canvas.winfo_width()
    height = canvas.winfo_height()
    if width < 10 or height < 10:
        return

    transformed_points = [transform_point(transform_matrix, pt) for pt in mesh.vertices]
    projected_points = [
        project_point_3d_to_2d(t_pt, width, height, config.projection_type, config.camera_distance)
        for t_pt in transformed_points
    ]

    draw_poly = config.mode in ("polygons", "polygons_wire", "all")
    draw_wire = config.mode in ("wireframe", "polygons_wire", "all")
    draw_pts  = config.mode in ("points", "all")

    # Полигоны (алгоритм художника)
    if draw_poly and mesh.polygons:
        light_dir = Vector3D(0.5, 0.7, 0.5).normalize()
        render_queue = []

        for poly in mesh.polygons:
            indices = poly.vertex_indices
            pts_3d = [transformed_points[idx] for idx in indices]

            v1 = Vector3D.from_points(pts_3d[0], pts_3d[1])
            v2 = Vector3D.from_points(pts_3d[0], pts_3d[-1])
            normal = v2.cross(v1).normalize()

            if config.backface_culling and normal.z <= 0:
                continue

            avg_z = sum(p.z for p in pts_3d) / float(len(pts_3d))
            poly_2d = []
            for idx in indices:
                sx, sy, _ = projected_points[idx]
                poly_2d.extend([sx, sy])

            fill_color = calculate_shaded_color(poly.base_color, normal, light_dir) if config.enable_lighting else poly.base_color
            outline_color = "#1565C0" if config.mode == "polygons_wire" else ""
            render_queue.append((avg_z, poly_2d, fill_color, outline_color))

        render_queue.sort(key=lambda item: item[0])
        for _, coords, f_col, o_col in render_queue:
            canvas.create_polygon(coords, fill=f_col, outline=o_col, width=1)

    # Прямые линии (каркас)
    if config.mode == "wireframe":
        for (i1, i2) in mesh.edges:
            x1, y1, _ = projected_points[i1]
            x2, y2, _ = projected_points[i2]
            canvas.create_line(x1, y1, x2, y2, fill=config.wireframe_color, width=1)

    # Точки
    if draw_pts:
        r = config.point_size
        pt_color = config.point_color
        for (x, y, _) in projected_points:
            canvas.create_oval(
                x - r, y - r, x + r, y + r,
                fill=pt_color,
                outline="#FFFFFF" if config.mode == "points" else pt_color,
                width=1
            )

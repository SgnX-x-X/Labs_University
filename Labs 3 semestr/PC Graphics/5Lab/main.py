import math
import tkinter as tk
from tkinter import ttk

from math3d import build_transform_matrix
from surface import build_teardrop_surface, SurfaceMesh
from renderer import RenderConfig, render_scene


class App3D(tk.Tk):
    def __init__(self):
        super().__init__()
        # Заголовок окна программы по заданию
        self.title("Номер группы, ФИО")
        self.geometry("1160x780")
        self.minsize(980, 680)
        self.configure(bg="#1E1E24")

        # Перемещение
        self.dx_var = tk.DoubleVar(value=0.0)
        self.dy_var = tk.DoubleVar(value=0.0)
        self.dz_var = tk.DoubleVar(value=0.0)

        # Вращение
        self.rx_var = tk.DoubleVar(value=-65.0)
        self.ry_var = tk.DoubleVar(value=0.0)
        self.rz_var = tk.DoubleVar(value=35.0)

        # Масштабирование
        self.scale_all_var = tk.DoubleVar(value=1.0)
        self.sx_var = tk.DoubleVar(value=1.0)
        self.sy_var = tk.DoubleVar(value=1.0)
        self.sz_var = tk.DoubleVar(value=1.0)

        # Параметры поверхности
        self.radius_var = tk.DoubleVar(value=120.0)
        self.n_alpha_var = tk.IntVar(value=24)
        self.n_beta_var = tk.IntVar(value=32)

        # Параметры рендеринга
        self.config = RenderConfig()
        self.config.enable_lighting = True
        self.render_mode_var = tk.StringVar(value="polygons_wire")

        self._mouse_last_x = 0
        self._mouse_last_y = 0

        # Построение поверхности
        self.mesh: SurfaceMesh = None
        self._rebuild_mesh()

        self._setup_styles()
        self._build_ui()
        self.after(50, self.redraw)

    def _setup_styles(self):
        """Настройка стилей интерфейса."""
        style = ttk.Style(self)
        try:
            style.theme_use('clam')
        except Exception:
            pass

        bg_dark = "#1E1E24"
        bg_card = "#2B2D42"
        fg_text = "#EDF2F4"
        accent = "#00ADB5"

        style.configure(".", background=bg_dark, foreground=fg_text, font=("Segoe UI", 9))
        style.configure("TLabel", background=bg_card, foreground=fg_text)
        style.configure("SubHeader.TLabel", font=("Segoe UI", 9, "bold"), foreground="#8D99AE", background=bg_card)
        style.configure("Val.TLabel", font=("Consolas", 9), foreground="#00E5FF", background=bg_card)

        style.configure("Card.TLabelframe", background=bg_card, relief="groove", borderwidth=1)
        style.configure("Card.TLabelframe.Label", background=bg_card, foreground=accent, font=("Segoe UI", 9, "bold"))
        style.configure("TRadiobutton", background=bg_card, foreground=fg_text)

        style.configure("Accent.TButton", font=("Segoe UI", 9, "bold"), background=accent, foreground="#FFFFFF")
        style.map("Accent.TButton", background=[("active", "#00FFF5")])

        style.configure("LightOn.TButton", font=("Segoe UI", 9, "bold"), background="#00ADB5", foreground="#FFFFFF")
        style.map("LightOn.TButton", background=[("active", "#00FFF5")])

        style.configure("LightOff.TButton", font=("Segoe UI", 9, "bold"), background="#5C6B73", foreground="#FFFFFF")
        style.map("LightOff.TButton", background=[("active", "#7D8C94")])

    def _build_ui(self):
        """Создание элементов интерфейса."""
        main_frame = tk.Frame(self, bg="#1E1E24")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Холст для рисования (слева)
        canvas_container = tk.Frame(main_frame, bg="#1E1E24")
        canvas_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 5), pady=10)

        self.canvas = tk.Canvas(
            canvas_container,
            bg=self.config.bg_color,
            highlightthickness=1,
            highlightbackground="#3A3D58"
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.canvas.bind("<Configure>", lambda e: self.redraw())
        self.canvas.bind("<ButtonPress-1>", self._on_left_press)
        self.canvas.bind("<B1-Motion>", self._on_left_drag)
        self.canvas.bind("<ButtonPress-3>", self._on_right_press)
        self.canvas.bind("<B3-Motion>", self._on_right_drag)
        self.canvas.bind("<MouseWheel>", self._on_mouse_wheel)

        tip_frame = tk.Frame(canvas_container, bg="#1E1E24")
        tip_frame.pack(fill=tk.X, pady=(4, 0))
        lbl_tip = tk.Label(
            tip_frame,
            text="Мышь: ЛКМ — вращение | ПКМ / Shift+ЛКМ — перемещение | Колесико — масштаб",
            bg="#1E1E24", fg="#8D99AE", font=("Segoe UI", 8)
        )
        lbl_tip.pack(side=tk.LEFT)

        # Боковая панель (справа)
        self.side_frame = tk.Frame(
            main_frame, bg="#2B2D42", width=350,
            highlightthickness=1, highlightbackground="#3A3D58",
            padx=10, pady=8
        )
        self.side_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(5, 10), pady=10)
        self.side_frame.pack_propagate(False)

        # 1. Меню графических функций вывода
        self._build_mode_section()

        # 2. Меню аффинных преобразований
        self._build_affine_section()

        # 3. Меню изменения параметров поверхности
        self._build_surface_params_section()

    def _build_mode_section(self):
        """1. Меню графических функций вывода и доп. задания (освещение)."""
        f = ttk.LabelFrame(self.side_frame, text="1. Графические функции вывода", style="Card.TLabelframe", padding=6)
        f.pack(fill=tk.X, pady=(0, 6))

        modes = [
            ("Полигоны + Сетка", "polygons_wire"),
            ("Полигоны", "polygons"),
            ("Прямые линии (Сетка)", "wireframe"),
            ("Точки", "points"),
            ("Все примитивы", "all"),
        ]

        for text, val in modes:
            r = ttk.Radiobutton(
                f, text=text, value=val,
                variable=self.render_mode_var,
                command=self._on_render_param_change
            )
            r.pack(anchor="w", pady=1)

        # Разделитель и кнопка доп. задания
        sep = tk.Frame(f, bg="#3A3D58", height=1)
        sep.pack(fill=tk.X, pady=(5, 5))

        lbl_extra = ttk.Label(f, text="Доп. задание (закраска с освещением):", style="SubHeader.TLabel")
        lbl_extra.pack(anchor="w", pady=(0, 2))

        self.btn_lighting = ttk.Button(
            f,
            text="💡 Освещение: ВКЛ",
            style="LightOn.TButton",
            command=self.toggle_lighting
        )
        self.btn_lighting.pack(fill=tk.X, pady=(2, 2))

    def _build_affine_section(self):
        """2. Меню аффинных преобразований."""
        f = ttk.LabelFrame(self.side_frame, text="2. Аффинные преобразования", style="Card.TLabelframe", padding=6)
        f.pack(fill=tk.X, pady=(0, 6))

        btn_reset = ttk.Button(f, text="↺ Сбросить преобразования", style="Accent.TButton", command=self.reset_transforms)
        btn_reset.pack(fill=tk.X, pady=(0, 4))

        # Перемещение
        lbl_t = ttk.Label(f, text="Перемещение (dX, dY, dZ):", style="SubHeader.TLabel")
        lbl_t.pack(anchor="w", pady=(1, 1))
        self.lbl_dx_val = self._create_slider(f, "dX:", self.dx_var, -250, 250, self._on_transform_change)
        self.lbl_dy_val = self._create_slider(f, "dY:", self.dy_var, -250, 250, self._on_transform_change)
        self.lbl_dz_val = self._create_slider(f, "dZ:", self.dz_var, -250, 250, self._on_transform_change)

        # Вращение
        lbl_r = ttk.Label(f, text="Вращение вокруг осей (Rx, Ry, Rz):", style="SubHeader.TLabel")
        lbl_r.pack(anchor="w", pady=(4, 1))
        self.lbl_rx_val = self._create_slider(f, "Rx (ось X):", self.rx_var, -180, 180, self._on_transform_change, suffix="°")
        self.lbl_ry_val = self._create_slider(f, "Ry (ось Y):", self.ry_var, -180, 180, self._on_transform_change, suffix="°")
        self.lbl_rz_val = self._create_slider(f, "Rz (ось Z):", self.rz_var, -180, 180, self._on_transform_change, suffix="°")

        # Масштабирование
        lbl_s = ttk.Label(f, text="Масштабирование (Sx, Sy, Sz):", style="SubHeader.TLabel")
        lbl_s.pack(anchor="w", pady=(4, 1))
        self.lbl_scale_all_val = self._create_slider(
            f, "Общий S:", self.scale_all_var, 0.2, 2.5, self._on_uniform_scale_change, step=0.05
        )
        self.lbl_sx_val = self._create_slider(f, "Sx:", self.sx_var, 0.2, 2.5, self._on_transform_change, step=0.05)
        self.lbl_sy_val = self._create_slider(f, "Sy:", self.sy_var, 0.2, 2.5, self._on_transform_change, step=0.05)
        self.lbl_sz_val = self._create_slider(f, "Sz:", self.sz_var, 0.2, 2.5, self._on_transform_change, step=0.05)

    def _build_surface_params_section(self):
        """3. Меню изменения параметров поверхности."""
        f = ttk.LabelFrame(self.side_frame, text="3. Изменение параметров", style="Card.TLabelframe", padding=6)
        f.pack(fill=tk.X)

        self.lbl_r_val = self._create_slider(f, "Радиус R:", self.radius_var, 50, 200, self._on_mesh_param_change)
        self.lbl_na_val = self._create_slider(f, "Сетка α:", self.n_alpha_var, 8, 48, self._on_mesh_param_change, step=2)
        self.lbl_nb_val = self._create_slider(f, "Сетка β:", self.n_beta_var, 12, 60, self._on_mesh_param_change, step=2)

    def _create_slider(self, parent, label_text, var, from_, to, callback, step=1.0, suffix=""):
        """Вспомогательная функция создания компактного слайдера со значением."""
        row = tk.Frame(parent, bg="#2B2D42")
        row.pack(fill=tk.X, pady=1)

        lbl = ttk.Label(row, text=label_text, width=10, anchor="w")
        lbl.pack(side=tk.LEFT)

        scale = ttk.Scale(
            row, from_=from_, to=to,
            variable=var, orient=tk.HORIZONTAL,
            command=lambda v: callback()
        )
        scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=4)

        val_lbl = ttk.Label(row, text=f"{var.get():.1f}{suffix}", width=6, anchor="e", style="Val.TLabel")
        val_lbl.pack(side=tk.RIGHT)
        return val_lbl

    def _rebuild_mesh(self):
        """Перестроение геометрии сетки при изменении параметров."""
        r = self.radius_var.get()
        na = int(self.n_alpha_var.get())
        nb = int(self.n_beta_var.get())
        self.mesh = build_teardrop_surface(R=r, n_alpha=na, n_beta=nb, center_mesh=True)

    def _on_mesh_param_change(self):
        self._update_slider_labels()
        self._rebuild_mesh()
        self.redraw()

    def toggle_lighting(self):
        """Включение/выключение алгоритма закраски полигонов с учетом освещенности."""
        self.config.enable_lighting = not self.config.enable_lighting
        if self.config.enable_lighting:
            self.btn_lighting.config(text="💡 Освещение: ВКЛ", style="LightOn.TButton")
        else:
            self.btn_lighting.config(text="💡 Освещение: ВЫКЛ", style="LightOff.TButton")
        self.redraw()

    def _on_transform_change(self):
        self._update_slider_labels()
        self.redraw()

    def _on_uniform_scale_change(self):
        val = self.scale_all_var.get()
        self.sx_var.set(val)
        self.sy_var.set(val)
        self.sz_var.set(val)
        self._on_transform_change()

    def _on_render_param_change(self):
        self.config.mode = self.render_mode_var.get()
        self.redraw()

    def _update_slider_labels(self):
        """Обновление значений на метках слайдеров."""
        self.lbl_dx_val.config(text=f"{self.dx_var.get():.0f}")
        self.lbl_dy_val.config(text=f"{self.dy_var.get():.0f}")
        self.lbl_dz_val.config(text=f"{self.dz_var.get():.0f}")

        self.lbl_rx_val.config(text=f"{self.rx_var.get():.0f}°")
        self.lbl_ry_val.config(text=f"{self.ry_var.get():.0f}°")
        self.lbl_rz_val.config(text=f"{self.rz_var.get():.0f}°")

        self.lbl_scale_all_val.config(text=f"{self.scale_all_var.get():.2f}")
        self.lbl_sx_val.config(text=f"{self.sx_var.get():.2f}")
        self.lbl_sy_val.config(text=f"{self.sy_var.get():.2f}")
        self.lbl_sz_val.config(text=f"{self.sz_var.get():.2f}")

        if hasattr(self, 'lbl_r_val'):
            self.lbl_r_val.config(text=f"{self.radius_var.get():.0f}")
            self.lbl_na_val.config(text=f"{int(self.n_alpha_var.get())}")
            self.lbl_nb_val.config(text=f"{int(self.n_beta_var.get())}")

    def reset_transforms(self):
        """Сброс аффинных преобразований к начальным значениям."""
        self.dx_var.set(0.0)
        self.dy_var.set(0.0)
        self.dz_var.set(0.0)

        self.rx_var.set(-65.0)
        self.ry_var.set(0.0)
        self.rz_var.set(35.0)

        self.scale_all_var.set(1.0)
        self.sx_var.set(1.0)
        self.sy_var.set(1.0)
        self.sz_var.set(1.0)

        self._update_slider_labels()
        self.redraw()

    def get_current_transform_matrix(self) -> list[list[float]]:
        """Вычисление матрицы композиции M = T * Rz * Ry * Rx * S."""
        dx, dy, dz = self.dx_var.get(), self.dy_var.get(), self.dz_var.get()
        rx_rad = math.radians(self.rx_var.get())
        ry_rad = math.radians(self.ry_var.get())
        rz_rad = math.radians(self.rz_var.get())
        sx, sy, sz = self.sx_var.get(), self.sy_var.get(), self.sz_var.get()
        return build_transform_matrix(dx, dy, dz, rx_rad, ry_rad, rz_rad, sx, sy, sz)

    def redraw(self):
        """Перерисовка сцены на холсте."""
        if not self.mesh:
            return
        mat = self.get_current_transform_matrix()
        render_scene(self.canvas, self.mesh, mat, self.config)

    def _on_left_press(self, event):
        self._mouse_last_x = event.x
        self._mouse_last_y = event.y

    def _on_left_drag(self, event):
        """Вращение мышью (или перемещение при зажатом Shift)."""
        dx = event.x - self._mouse_last_x
        dy = event.y - self._mouse_last_y
        self._mouse_last_x = event.x
        self._mouse_last_y = event.y

        if event.state & 0x0001:
            self.dx_var.set(self.dx_var.get() + dx)
            self.dy_var.set(self.dy_var.get() - dy)
        else:
            sens = 0.5
            new_rx = self.rx_var.get() + dy * sens
            new_rz = self.rz_var.get() + dx * sens

            if new_rx > 180: new_rx -= 360
            if new_rx < -180: new_rx += 360
            if new_rz > 180: new_rz -= 360
            if new_rz < -180: new_rz += 360

            self.rx_var.set(new_rx)
            self.rz_var.set(new_rz)

        self._update_slider_labels()
        self.redraw()

    def _on_right_press(self, event):
        self._mouse_last_x = event.x
        self._mouse_last_y = event.y

    def _on_right_drag(self, event):
        """Перемещение объекта правой кнопкой мыши."""
        dx = event.x - self._mouse_last_x
        dy = event.y - self._mouse_last_y
        self._mouse_last_x = event.x
        self._mouse_last_y = event.y

        self.dx_var.set(self.dx_var.get() + dx)
        self.dy_var.set(self.dy_var.get() - dy)

        self._update_slider_labels()
        self.redraw()

    def _on_mouse_wheel(self, event):
        """Масштабирование колесиком мыши."""
        scale_factor = 1.1 if event.delta > 0 else 0.9
        cur_scale = self.scale_all_var.get()
        new_scale = max(0.2, min(2.5, cur_scale * scale_factor))
        self.scale_all_var.set(new_scale)
        self._on_uniform_scale_change()


if __name__ == "__main__":
    app = App3D()
    app.mainloop()

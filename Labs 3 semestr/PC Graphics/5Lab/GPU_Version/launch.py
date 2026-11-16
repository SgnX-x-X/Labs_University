"""
Скрипт запуска аппаратной GPU-версии (WebGL 2.0 / GLSL Shaders)
Открывает index.html в браузере по умолчанию с аппаратным ускорением на видеокарте.
"""

import os
import webbrowser

def main():
    html_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "index.html"))
    print("=" * 60)
    print("Запуск GPU-версии 3D визуализации поверхности «Капля_1»")
    print(f"Файл: {html_path}")
    print("Вычисления выполняются на шейдерных ядрах вашей видеокарты (GPU).")
    print("=" * 60)
    webbrowser.open(f"file:///{html_path}")

if __name__ == "__main__":
    main()

import os
import sys
import webview

def get_html_path():
    # Определяет путь к index.html как при обычном запуске, так и внутри собранного .exe
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, 'index.html')

if __name__ == '__main__':
    window = webview.create_window(
        title='PipeStress Open — Расчёт трубопроводов (МКЭ)',
        url=get_html_path(),
        width=1440,
        height=900,
        min_size=(1024, 700)
    )
    webview.start()

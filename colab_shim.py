# colab_shim.py
import sys, types, os
try:
    import tkinter as _tk
    from tkinter import filedialog as _fd
except Exception:
    _tk = None

def _upload():
    if _tk is None:
        p = input("업로드할 파일 경로를 붙여넣으세요: ").strip('" ').strip()
        if not p or not os.path.isfile(p):
            return {}
        with open(p, "rb") as f:
            return {os.path.basename(p): f.read()}
    root = _tk.Tk(); root.withdraw()
    paths = _fd.askopenfilenames(title="업로드할 파일 선택")
    data = {}
    for p in paths:
        with open(p, "rb") as f:
            data[os.path.basename(p)] = f.read()
    return data

google = types.ModuleType("google")
colab = types.ModuleType("google.colab")
files = types.ModuleType("google.colab.files")
files.upload = _upload
colab.files = files
google.colab = colab
sys.modules["google"] = google
sys.modules["google.colab"] = colab
sys.modules["google.colab.files"] = files
print("[shim] google.colab.files.upload 준비 완료")

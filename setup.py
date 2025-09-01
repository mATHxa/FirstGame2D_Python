import os.path
from cx_Freeze import setup, Executable

path = "./assets"
assets_list = os.listdir(path)
assets_list_completa = [os.path.join(path, assets).replace('\\', '/') for assets in assets_list]
print(assets_list_completa)

executables = [Executable("main.py")]
files = {"include_files": assets_list_completa, "packages":["pygame"]}

setup(
    name = "FirstGame2D",
    version = "1.0",
    description = "Combat Stars app",
    options = {"build_exe": {"packages":["pygame"]}},
    executables = executables,
)
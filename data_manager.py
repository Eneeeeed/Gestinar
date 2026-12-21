import pandas as pd
import os
import sys

def obtener_base_dir():
    # Si está empaquetado como .exe (PyInstaller), usa la carpeta real del ejecutable
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

BASE_DIR = obtener_base_dir()
RUTA_DATA_DIR = os.path.join(BASE_DIR, "data")
RUTA_EXCEL = os.path.join(RUTA_DATA_DIR, "Data.xlsx")
COLUMNAS = ["ITEM", "Descripcion", "Unidad de medida", "Cantidad"]  # Ajusta a los nombres exactos de tu Excel

def cargar_inventario():
    if not os.path.exists(RUTA_EXCEL):
        return pd.DataFrame(columns=COLUMNAS)
    return pd.read_excel(RUTA_EXCEL)

def guardar_inventario(df):
    os.makedirs(RUTA_DATA_DIR, exist_ok=True)
    df.to_excel(RUTA_EXCEL, index=False)
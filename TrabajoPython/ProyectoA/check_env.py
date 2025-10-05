# check_env.py

import sys
import subprocess

print("Ruta de Python:", sys.executable)

try:
    import requests
    print("Versión de requests:", requests.__version__)
except ImportError:
    print("El paquete 'requests' no está instalado en este entorno.")

print("\nPaquetes instalados:")
subprocess.run([sys.executable, "-m", "pip", "list"])

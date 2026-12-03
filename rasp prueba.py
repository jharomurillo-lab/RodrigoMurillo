import subprocess
import socket
import time

def leer_temperatura():
    with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
        return float(f.read()) / 1000.0

def leer_voltaje():
    salida = subprocess.check_output(["vcgencmd", "get_throttled"], text=True).strip()
    return salida

def obtener_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "Sin conexión a internet"

print(f"IP Local: {obtener_ip()} | Estado energía: {leer_voltaje()}")
print("Presiona Ctrl + C para detener...\n")

try:
    while True:
        temp = leer_temperatura()
        print(f"Temperatura CPU: {temp:.1f} °C")
        time.sleep(1)
except KeyboardInterrupt:
    print("\nPrueba finalizada.")
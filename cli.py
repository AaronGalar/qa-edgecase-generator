import argparse
import json
import csv
from generator import generar_perfil_prueba

def exportar_datos(cantidad, formato, nombre_archivo):
    datos = [generar_perfil_prueba() for _ in range(cantidad)]
    
    if formato == "json":
        archivo_salida = f"{nombre_archivo}.json"
        with open(archivo_salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        print(f"✅ ¡Éxito! Se han generado {cantidad} registros en '{archivo_salida}'")
        
    elif formato == "csv":
        archivo_salida = f"{nombre_archivo}.csv"
        keys = datos[0].keys()
        with open(archivo_salida, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(datos)
        print(f"✅ ¡Éxito! Se han generado {cantidad} registros en '{archivo_salida}'")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="🛠️ Generator de Test Data y Edge Cases para QA")
    parser.add_argument("-c", "--count", type=int, default=1, help="Número de registros a generar (por defecto: 1)")
    parser.add_argument("-f", "--format", choices=["json", "csv"], default="json", help="Formato de salida (json o csv)")
    parser.add_argument("-o", "--output", type=str, default="test_data", help="Nombre del archivo de salida")
    
    args = parser.parse_args()
    exportar_datos(args.count, args.format, args.output)
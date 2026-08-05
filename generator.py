
import random
from datetime import datetime

LETRAS_DNI = "TRWAGMYFPDXBNJZSQVHLCKE"

# Lista de strings clásicos para romper formularios
EDGE_CASE_STRINGS = [
    "José-María con Ñ y tildes",  # Caracteres especiales
    "O'Connor & Sons <script>alert('xss')</script>",  # Inyección XSS / Comillas
    "' OR '1'='1' --",  # SQL Injection
    "🚀 QaTester_2026_🧪",  # Emojis / UTF-8
    "A" * 255,  # Texto muy largo (255 caracteres)
    "   espacios_al_inicio_y_final   ",  # Espacios sin trim
]

def generar_dni(valido=True):
    """Genera un DNI español válido o inválido."""
    numero = random.randint(10000000, 99999999)
    letra_correcta = LETRAS_DNI[numero % 23]
    
    if valido:
        return f"{numero}{letra_correcta}"
    else:
        # Cogemos una letra incorrecta a propósito
        letra_incorrecta = random.choice([l for l in LETRAS_DNI if l != letra_correcta])
        return f"{numero}{letra_incorrecta}"

def generar_fecha_bisiesta():
    """Devuelve siempre una fecha de año bisiesto para probar fechas límite."""
    anios_bisiestos = [1996, 2000, 2004, 2020, 2024, 2028]
    anio = random.choice(anios_bisiestos)
    return f"{anio}-02-29"

def generar_perfil_prueba():
    """Genera un objeto completo de pruebas con casos límite."""
    return {
        "dni_valido": generar_dni(valido=True),
        "dni_invalido": generar_dni(valido=False),
        "nombre_edge_case": random.choice(EDGE_CASE_STRINGS),
        "email_valido": f"test.qa+{random.randint(100,999)}@gmail.com",
        "email_invalido": "usuario_sin_arroba.com",
        "fecha_nacimiento_bisiesta": generar_fecha_bisiesta(),
        "telefono_espanol": f"+346{random.randint(10000000, 99999999)}"
    }
# 🛠️ QA Edge-Case & Test Data Generator

Herramienta en Python para la generación automática de datos de prueba con casos límite (*edge cases*) orientados a pruebas manuales y automatizadas en entornos de habla hispana (España).

## 🚀 Características
- Generación de **DNIs válidos e inválidos** (cálculo real de letra).
- Inyección de **strings orientados a bordes**: XSS, SQLi, Emojis, UTF-8 y caracteres especiales.
- Fechas de prueba en **años bisiestos**.
- Exportación directa a **JSON** o **CSV**.

## 📦 Uso
```bash
# Generar 5 registros en JSON
python cli.py --count 5 --format json --output mis_pruebas

# Generar 10 registros en CSV
python cli.py --count 10 --format csv  
#!/bin/bash

# --- CONFIGURACIÓN DEL FRAMEWORK ACAF ---
# Auditor: Daniel Mejia - CUN 2026

echo "----------------------------------------------------"
echo "🛡️  INSTALADOR DEL FRAMEWORK ACAF (Nivel 20)"
echo "----------------------------------------------------"

# 1. Creación de la estructura de carpetas
echo "[*] Verificando estructura de directorios..."
mkdir -p data modules reports exports engine

# 2. Instalación de dependencias de Python
echo "[*] Instalando dependencias necesarias via pip3..."
pip3 install firebase-admin requests reportlab

# 3. Dar permisos de ejecución a los archivos principales
echo "[*] Ajustando permisos de ejecución..."
chmod +x main.py
chmod +x dashboard.py

# 4. Verificación de archivos críticos
if [ -f "data/serviceAccountKey.json" ]; then
    echo "✅ Llave de Firebase detectada."
else
    echo "⚠️  AVISO: No olvides poner tu serviceAccountKey.json en la carpeta /data"
fi

echo "----------------------------------------------------"
echo "✅ INSTALACIÓN COMPLETADA CON ÉXITO"
echo "Para iniciar el auditor use: python3 main.py"
echo "Para ver el panel de control use: python3 dashboard.py"
echo "----------------------------------------------------"

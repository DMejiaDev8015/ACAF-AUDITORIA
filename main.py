import firebase_admin
from firebase_admin import credentials, firestore
import datetime
import time
import os
import subprocess

# Módulos ACAF
from modules.scanner import ejecutar_escaneo
from engine.rules_engine import RulesEngine
from modules.reporter import generar_pdf_auditoria
from modules.web_auditor import auditar_pagina_web
from modules.exporter_csv import exportar_a_csv

def lanzar_alerta_mac(msg):
    """Lanza una notificación visual nativa en macOS."""
    try:
        cmd = f'display notification "{msg}" with title "⚠️ ACAF ALERTA CRÍTICA" sound name "Glass"'
        subprocess.run(["osascript", "-e", cmd])
    except:
        pass

def iniciar_ciclo_nivel_17():
    # 1. Conexión a Firebase
    ruta_cred = "data/serviceAccountKey.json"
    if not firebase_admin._apps:
        cred = credentials.Certificate(ruta_cred)
        firebase_admin.initialize_app(cred)
    db = firestore.client()
    
    # 2. Cargar Motor de Reglas
    motor = RulesEngine("data/rules.json")

    # 3. Configuración de Objetivos
    # Top 16 puertos para escaneo extendido
    puertos_objetivo = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 1433, 3306, 3389, 5432, 8080]
    targets_red = ["10.33.211.75", "10.33.211.1", "8.8.8.8"]
    urls_web = ["https://www.google.com", "http://example.com"]
    
    print(f"\n--- 🛰️ ACAF NIVEL 17: MODO EXTENDIDO - {datetime.datetime.now().strftime('%H:%M:%S')} ---")

    # --- FASE 1: AUDITORÍA DE RED ---
    for ip in targets_red:
        res_raw = ejecutar_escaneo(ip, puertos_objetivo)
        hallazgos_red = motor.evaluar(res_raw)
        score_red = sum(h["risk_score"] for h in hallazgos_red)
        
        # Estructura compatible con PDF y Excel
        reporte_red = {
            "fecha": datetime.datetime.now(),
            "objetivo": ip,
            "tipo": "RED_EXTENDIDA",
            "score_total": score_red,
            "nivel_riesgo": "CRÍTICO" if score_red >= 15 else "ALTO" if score_red >= 10 else "BAJO",
            "hallazgos": hallazgos_red,
            "ubicacion": "Red Local / Intranet"
        }
        
        # Subir a la nube y generar PDF
        db.collection("reportes").add(reporte_red)
        generar_pdf_auditoria(reporte_red)
        
        if score_red >= 10:
            lanzar_alerta_mac(f"Riesgo detectado en IP: {ip}")
        print(f"✅ Análisis de Red finalizado para: {ip}")

    # --- FASE 2: AUDITORÍA WEB ---
    for url in urls_web:
        # El web_auditor ya devuelve 'hallazgos', 'score_total' y 'nivel_riesgo'
        res_web = auditar_pagina_web(url)
        
        # Añadimos la fecha antes de subir a Firebase
        res_web["fecha"] = datetime.datetime.now()
        res_web["tipo"] = "WEB_FORENSE"
        
        db.collection("reportes").add(res_web)
        generar_pdf_auditoria(res_web)
        
        if res_web.get("score_total", 0) >= 15:
            lanzar_alerta_mac(f"RIESGO CRÍTICO en Web: {url}")
        print(f"✅ Análisis Web finalizado para: {url}")

    # --- FASE 3: EXPORTACIÓN A EXCEL ---
    archivo_csv = exportar_a_csv(db)
    if archivo_csv:
        print(f"\n📊 BASE DE DATOS EXCEL ACTUALIZADA: {archivo_csv}")

if __name__ == "__main__":
    try:
        while True:
            iniciar_ciclo_nivel_17()
            print("\n⏲️ Ciclo completado con éxito. Próximo escaneo en 60 segundos...")
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n[!] Framework ACAF detenido por el Auditor Daniel Mejia.")
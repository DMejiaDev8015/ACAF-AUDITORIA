from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import datetime
import os

def generar_pdf_auditoria(datos_reporte):
    if not os.path.exists('reports'):
        os.makedirs('reports')

    timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    objetivo_limpio = datos_reporte['objetivo'].replace('https://', '').replace('http://', '').replace('/', '_').replace(':', '_')
    nombre_archivo = f"reports/ACAF_Report_{objetivo_limpio}_{timestamp}.pdf"
    
    c = canvas.Canvas(nombre_archivo, pagesize=letter)
    width, height = letter

    # --- ENCABEZADO ---
    c.setFillColor(colors.HexColor("#1B2631")) 
    c.rect(0, height - 80, width, 80, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 45, "INFORME DE AUDITORÍA DIGITAL ACAF")
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 65, f"Emisión: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}")
    c.drawString(400, height - 65, "Auditor: Daniel Mejia")

    # --- DATOS DEL OBJETIVO ---
    y = height - 130
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "1. RESUMEN TÉCNICO Y GEOLOCALIZACIÓN")
    
    y -= 25
    c.setFont("Helvetica", 11)
    c.drawString(70, y, f"Objetivo: {datos_reporte['objetivo']}")
    
    # NUEVO: Ubicación en el PDF
    y -= 20
    ubicacion = datos_reporte.get('ubicacion', 'Local / No aplica')
    c.setFont("Helvetica-Bold", 11)
    c.drawString(70, y, "Ubicación Física:")
    c.setFont("Helvetica", 11)
    c.drawString(170, y, f"{ubicacion}")
    
    y -= 20
    c.drawString(70, y, f"Nivel de Riesgo: {datos_reporte['nivel_riesgo']}")

    # --- HALLAZGOS ---
    y -= 45
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "2. HALLAZGOS DETECTADOS")
    y -= 10
    c.line(50, y, 550, y)

    if not datos_reporte['hallazgos']:
        y -= 30
        c.setFont("Helvetica-Oblique", 11)
        c.drawString(70, y, "No se detectaron vulnerabilidades en este ciclo.")
    else:
        for h in datos_reporte['hallazgos']:
            y -= 35
            c.setFont("Helvetica-Bold", 11)
            c.setFillColor(colors.red if h.get('risk_score', 0) >= 8 else colors.orange)
            c.drawString(60, y, f"• {h['name']}")
            y -= 15
            c.setFillColor(colors.black)
            c.setFont("Helvetica", 10)
            c.drawString(80, y, f"Recomendación: {h['recommendation']}")

    c.save()
    return nombre_archivo
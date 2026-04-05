import csv
import datetime
import os

def exportar_a_csv(db):
    """Extrae los reportes de Firebase y los guarda en un archivo compatible con Excel."""
    if not os.path.exists('exports'):
        os.makedirs('exports')

    fecha_hoy = datetime.datetime.now().strftime('%Y%m%d')
    filename = f"exports/Auditoria_ACAF_{fecha_hoy}.csv"
    
    try:
        # Consultamos la colección de reportes en la nube
        docs = db.collection("reportes").order_by("fecha", direction="DESCENDING").stream()
        
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Encabezados para tu tabla de Excel
            writer.writerow(["FECHA", "OBJETIVO", "TIPO", "RIESGO", "SCORE", "UBICACION"])
            
            for doc in docs:
                d = doc.to_dict()
                f_raw = d.get("fecha")
                # Formatear la fecha para que Excel no la dañe
                fecha_str = f_raw.strftime('%d/%m/%Y %H:%M') if hasattr(f_raw, 'strftime') else "N/A"
                
                writer.writerow([
                    fecha_str,
                    d.get("objetivo", "N/A"),
                    d.get("tipo", "N/A"),
                    d.get("nivel_riesgo", "N/A"),
                    d.get("score_total", 0),
                    d.get("ubicacion", "Local/No aplica")
                ])
        
        return filename
    except Exception as e:
        print(f"[X] Error en exportación CSV: {e}")
        return None
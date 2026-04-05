import firebase_admin
from firebase_admin import credentials, firestore
import datetime
import os

def mostrar_resumen():
    if not firebase_admin._apps:
        cred = credentials.Certificate("data/serviceAccountKey.json")
        firebase_admin.initialize_app(cred)
    db = firestore.client()
    
    docs = list(db.collection("reportes").stream())
    total = len(docs)
    hoy = datetime.date.today()
    exitos_hoy = 0
    riesgos_hoy = 0

    for doc in docs:
        d = doc.to_dict()
        fecha_aud = d.get("fecha")
        if fecha_aud and hasattr(fecha_aud, 'date') and fecha_aud.date() == hoy:
            if d.get("nivel_riesgo") == "BAJO":
                exitos_hoy += 1
            else:
                riesgos_hoy += 1

    print("\n" + "="*45)
    print(f"📊  ACAF HEALTH CHECK - {hoy}")
    print("="*45)
    print(f"Total Auditorías: {total}")
    print(f"✅ Objetivos Seguros Hoy: {exitos_hoy}")
    print(f"⚠️  Riesgos Detectados Hoy: {riesgos_hoy}")
    
    if total > 0:
        salud = (exitos_hoy / (exitos_hoy + riesgos_hoy) * 100) if (exitos_hoy + riesgos_hoy) > 0 else 100
        print(f"🛡️  INDICE DE SALUD DIARIO: {salud:.1f}%")
    print("="*45 + "\n")

if __name__ == "__main__":
    mostrar_resumen()
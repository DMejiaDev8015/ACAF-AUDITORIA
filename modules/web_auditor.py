import requests
import socket

def buscar_subdominios(dominio):
    """Prueba subdominios comunes para encontrar sitios ocultos."""
    comunes = ['www', 'dev', 'test', 'admin', 'mail', 'api']
    encontrados = []
    for sub in comunes:
        try:
            url_sub = f"{sub}.{dominio}"
            socket.gethostbyname(url_sub)
            encontrados.append(url_sub)
        except:
            pass
    return encontrados

def auditar_pagina_web(url):
    print(f"\n[*] Auditoría Nivel 19 (OSINT) en: {url}...")
    dominio_limpio = url.replace("https://", "").replace("http://", "").split("/")[0]
    
    # NUEVO: Búsqueda de subdominios
    subs = buscar_subdominios(dominio_limpio)
    if subs: print(f"🔍 Subdominios detectados: {', '.join(subs)}")

    reporte_web = {
        "objetivo": url, 
        "subdominios": subs,
        "hallazgos": [],
        "score_total": 0,
        "nivel_riesgo": "BAJO"
    }

    try:
        # Lógica de seguridad anterior (SSL, etc.)
        res = requests.get(url, timeout=5)
        if not url.startswith("https"):
            reporte_web["hallazgos"].append({"name": "Sin SSL", "risk_score": 8, "recommendation": "Cifrar sitio"})
            reporte_web["score_total"] += 8
        
        # Si encontró subdominios sensibles, sube el riesgo
        if any(s in ['admin', 'dev', 'test'] for s in [sub.split('.')[0] for sub in subs]):
            reporte_web["hallazgos"].append({
                "name": "Subdominios Críticos Expuestos", 
                "risk_score": 5, 
                "recommendation": "Asegurar que sitios dev/admin no sean públicos."
            })
            reporte_web["score_total"] += 5

        reporte_web["nivel_riesgo"] = "ALTO" if reporte_web["score_total"] >= 10 else "BAJO"
    except:
        pass
        
    return reporte_web
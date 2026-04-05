import socket

def ejecutar_escaneo(ip, puertos):
    """Escanea una lista de puertos en una IP específica de forma optimizada."""
    print(f"[*] Escaneo Extendido en: {ip}...")
    resultados = {"ip": ip, "puertos_abiertos": []}
    
    for puerto in puertos:
        # Creamos el socket con un timeout muy corto para ir rápido
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5) # 0.5 segundos por puerto
        
        result = sock.connect_ex((ip, puerto))
        if result == 0:
            # Intentamos identificar el servicio si es posible
            try:
                servicio = socket.getservbyport(puerto)
            except:
                servicio = "Desconocido"
            
            resultados["puertos_abiertos"].append({
                "puerto": puerto,
                "servicio": servicio
            })
        sock.close()
    
    return resultados
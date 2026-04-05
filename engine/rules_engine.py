import json
import os

class RulesEngine:
    def __init__(self, rules_file):
        self.rules = []
        if os.path.exists(rules_file):
            try:
                with open(rules_file, 'r') as f:
                    self.rules = json.load(f)
            except Exception as e:
                print(f"[X] Error cargando reglas: {e}")

    def evaluar(self, scan_results):
        hallazgos = []
        # scan_results['puertos_abiertos'] es una lista de diccionarios
        for puerto_detectado in scan_results.get('puertos_abiertos', []):
            num_puerto = puerto_detectado.get('puerto')
            
            # Buscamos si ese puerto tiene una regla definida en nuestro JSON
            for regla in self.rules:
                if regla.get('port') == num_puerto:
                    hallazgos.append({
                        "name": regla.get('name'),
                        "risk_score": regla.get('risk_score'),
                        "recommendation": regla.get('recommendation')
                    })
        return hallazgos
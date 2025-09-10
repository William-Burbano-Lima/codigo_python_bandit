# Ejercicio 19: Petición HTTP sin verificación de certificado
import requests
requests.get("https://example.com", verify=False)

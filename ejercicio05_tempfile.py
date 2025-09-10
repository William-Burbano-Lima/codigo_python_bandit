# Ejercicio 5: Archivo temporal inseguro
import tempfile
f = tempfile.NamedTemporaryFile(delete=False)
f.write(b"datos sensibles\n")
f.close()

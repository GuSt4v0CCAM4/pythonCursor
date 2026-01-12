# 1. Pedir al usuario la ruta de un archivo de texto.
# 2. Leer el contenido del archivo.
archivo = input("Ingrese la ruta del archivo: ")
try:
    with open(archivo, "r", encoding="utf-8") as f:
        texto = f.read()
except FileNotFoundError:
    print("El archivo no existe")
    exit()
# 3. Separar en palabras.
# 4. Contar número total de palabras.
import re
palabras = re.findall(r"\w+", texto.lower())
contador = len(palabras)
print(f"El numero total de palabras es: {contador}" )
# 5. (Opcional) Mostrar las 10 palabras más frecuentes y su conteo.
from collections import Counter
contador = Counter(palabras)
mas_comunes = contador.most_common(10)
print(f"Las 10 palabras mas comunes son: {mas_comunes}" )
for palabra, freq in mas_comunes:
    print(f"{palabra}: {freq}")
import os
from pathlib import Path

def organizar_carpeta():
    # 1. Configurar la carpeta objetivo (puedes cambiarla por Path.home() / "Downloads")
    # Usaremos una carpeta llamada 'Descargas_Prueba' para evitar desordenar tus archivos reales
    carpeta_objetivo = Path.home() / "Downloads" 
    
    # 2. Definir categorías y sus extensiones
    categorias = {
        "Imagenes": [".png", ".jpg", ".jpeg", ".gif", ".bmp"],
        "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
        "Videos": [".mp4", ".avi", ".mkv", ".mov"],
        "Musica": [".mp3", ".wav", ".flac"],
        "Comprimidos": [".zip", ".rar", ".tar", ".gz"]
    }

    # 3. Crear un mapa inverso: extensión -> categoría
    # Esto hace que buscar la carpeta sea mucho más rápido
    extension_a_categoria = {}
    for categoria, extensiones in categorias.items():
        for ext in extensiones:
            extension_a_categoria[ext.lower()] = categoria

    # 4. Verificar si la carpeta existe
    if not carpeta_objetivo.exists():
        print(f"❌ La carpeta {carpeta_objetivo} no existe.")
        return

    print(f"📂 Organizando archivos en: {carpeta_objetivo}...")

    # 5. Listar solo archivos (ignorar carpetas ya existentes)
    archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]
    
    contador = 0
    for archivo in archivos:
        # Evitar mover el propio script si está en la misma carpeta
        if archivo.name == "app.py":
            continue

        # Obtener extensión y determinar categoría
        ext = archivo.suffix.lower()
        categoria = extension_a_categoria.get(ext, "Otros")

        # Definir ruta de destino
        destino_dir = carpeta_objetivo / categoria
        
        # Crear la subcarpeta si no existe
        destino_dir.mkdir(exist_ok=True)

        # Mover el archivo (manejando posibles nombres duplicados)
        try:
            ruta_final = destino_dir / archivo.name
            
            # Si el archivo ya existe en el destino, no sobreescribir automáticamente
            if ruta_final.exists():
                print(f"⚠️ Saltado: {archivo.name} ya existe en {categoria}")
            else:
                archivo.rename(ruta_final)
                print(f"✅ Movido: {archivo.name} ➡️ {categoria}/")
                contador += 1
        except Exception as e:
            print(f"❌ Error al mover {archivo.name}: {e}")

    print(f"\n✨ ¡Listo! Se movieron {contador} archivos.")

if __name__ == "__main__":
    organizar_carpeta()
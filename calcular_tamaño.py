import os

# Calcular el tamaño del archivo
archivo = "ArchivoPrueba.txt"
if os.path.exists(archivo):
    tamaño_bytes = os.path.getsize(archivo)
    tamaño_kb = tamaño_bytes / 1024
    tamaño_mb = tamaño_bytes / (1024 * 1024)
    
    print(f"Archivo: {archivo}")
    print(f"Tamaño en bytes: {tamaño_bytes:,} bytes")
    print(f"Tamaño en KB: {tamaño_kb:.2f} KB")
    print(f"Tamaño en MB: {tamaño_mb:.4f} MB")
    
    # También contar líneas y caracteres
    with open(archivo, 'r', encoding='utf-8') as file:
        contenido = file.read()
        num_lineas = len(contenido.splitlines())
        num_caracteres = len(contenido)
        
    print(f"Número de líneas: {num_lineas}")
    print(f"Número de caracteres: {num_caracteres:,}")
    
else:
    print(f"El archivo {archivo} no existe")

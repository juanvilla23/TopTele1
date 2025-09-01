import os

archivo_nombre = "Archivo128MB.txt"  # Usar el archivo grande
if os.path.exists(archivo_nombre):
    tamaño_bytes = os.path.getsize(archivo_nombre)
    tamaño_mb = tamaño_bytes / (1024 * 1024)
    print(f"El archivo {archivo_nombre} tiene {tamaño_mb:.2f} MB")

with open(archivo_nombre, "rb") as file:
    contadorChunks = 0
    while True:
        chunk = file.read(1024 * 1024)  # lee todo el archivo en bloques de 1 MB
        if chunk:
            contadorChunks += 1
            print(f"Chunk {contadorChunks}: {len(chunk):,} bytes")
        if not chunk:
            break
        # aquí enviarías este chunk por gRPC

print(f"El archivo tiene {contadorChunks} chunks")
import os

archivo_nombre = "ArchivoPrueba.txt"
if os.path.exists(archivo_nombre):
    tamaño_bytes = os.path.getsize(archivo_nombre)
    tamaño_kb = tamaño_bytes / 1024
    print(f"El archivo {archivo_nombre} tiene {tamaño_kb:.2f} KB")

with open(archivo_nombre, "rb") as file:
    contadorChunks = 0
    while True:
        chunk = file.read(100)  # lee en bloques de 100 bytes
        if chunk:
            contadorChunks += 1
            print(f"Chunk {contadorChunks}: {len(chunk)} bytes")
        if not chunk:
            break
        # aquí enviarías este chunk por gRPC

print(f"El archivo tiene {contadorChunks} chunks")


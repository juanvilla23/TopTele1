import os
import time

def generar_archivo_128mb():
    """Genera un archivo de exactamente 128 MB"""
    
    # Configuración
    target_size = 128 * 1024 * 1024  # 128 MB en bytes
    archivo_nombre = "Archivo128MB.txt"
    
    # Texto base que se repetirá (aproximadamente 100 bytes)
    texto_base = """Este es un archivo de prueba de 128 MB para demostrar la lectura en bloques de archivos grandes.
Cada línea contiene información adicional para llenar el archivo hasta el tamaño objetivo.
"""
    
    print(f"Generando archivo de {target_size:,} bytes ({target_size / (1024*1024):.0f} MB)...")
    print(f"Archivo: {archivo_nombre}")
    
    # Calcular cuántas veces necesitamos repetir el texto
    texto_base_bytes = texto_base.encode('utf-8')
    repeticiones_necesarias = target_size // len(texto_base_bytes) + 1
    
    print(f"Tamaño del texto base: {len(texto_base_bytes):,} bytes")
    print(f"Repeticiones necesarias: {repeticiones_necesarias:,}")
    print("Generando archivo...")
    
    start_time = time.time()
    
    # Crear el archivo
    with open(archivo_nombre, "w", encoding="utf-8") as file:
        for i in range(repeticiones_necesarias):
            # Agregar número de bloque para identificar secciones
            file.write(f"=== BLOQUE {i+1:08d} ===\n")
            file.write(texto_base)
            file.write(f"Esta es la línea {i+1:,} de {repeticiones_necesarias:,} repeticiones.\n")
            file.write("Contenido adicional para llenar el archivo hasta 128 MB.\n" * 5)
            file.write("\n")
            
            # Mostrar progreso cada 1000 bloques
            if (i + 1) % 1000 == 0:
                elapsed = time.time() - start_time
                print(f"Progreso: {i+1:,} bloques completados ({elapsed:.1f}s)")
    
    # Verificar el tamaño final
    file_size = os.path.getsize(archivo_nombre)
    elapsed_total = time.time() - start_time
    
    print(f"\n✅ Archivo creado exitosamente!")
    print(f"Archivo: {archivo_nombre}")
    print(f"Tamaño final: {file_size:,} bytes ({file_size / (1024*1024):.2f} MB)")
    print(f"Tiempo de generación: {elapsed_total:.1f} segundos")
    
    if file_size >= target_size:
        print("✅ El archivo tiene al menos 128 MB")
    else:
        print(f"❌ El archivo es más pequeño que 128 MB (falta {target_size - file_size:,} bytes)")
    
    return archivo_nombre

if __name__ == "__main__":
    generar_archivo_128mb()


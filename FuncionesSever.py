import uuid       # Librería para generar identificadores únicos (block_id)
import json       # Para guardar/leer el manifest en formato JSON
import hashlib    # Para calcular hashes SHA-256 de los bloques
from pathlib import Path  # Manejo de rutas de archivos de forma más clara



def split_file_into_blocks(input_file_path: str, out_dir:str):
# Tamaño fijo de bloque: 64 MB (en bytes, no bits)
    BLOCK_SIZE = 64 * 1024 * 1024   #Tamaño del bloque

# Tamaño de chunk de lectura/escritura: 1 MB
    CHUNK_SIZE = 1 * 1024 * 1024    
    """Divide un archivo en bloques de 64MB 
       y crea un manifesto con los hashes de los bloques"""

    input_path = Path(input_file_path) #Convierte la ruta de entrada en un objeto Path
    out_dir = Path(out_dir) #Convierte la ruta de salida en un objeto Path

    block_dir = out_dir/ "blocks" #Crea el directorio de bloques
    chunk_temp= out_dir / "chunk_temp" #Crea el archivo temporal

    manfiest= {
        "file_name": input_path.name, #Nombre del archivo
        "file_size": input_path.stat().st_size, #Tamaño del archivo en bytes
        "blocks": BLOCK_SIZE, #Tamaño del bloque
        "blocks": []  
    }
    
    with input_path.open("rb") as file:
        remaining_bytes= manfiest["file_size"]
        while remaining_bytes > 0: #Mientras haya bytes por leer
            toCheck_send = min(BLOCK_SIZE, remaining_bytes) #Tamaño del bloque
            block_id = str(uuid.uuid4())# Generamos un identificador único para este bloque
            hasher = hashlib.sha256()# Objeto hash para calcular SHA-256

            written = 0  # contador de bytes escritos en este bloque
            with chunk_temp.open("wb") as chunk_file:
                while written < toCheck_send:
                    read_sz = min(CHUNK_SIZE, toCheck_send - written)
                    data=file.read(read_sz)
                    if not data:
                        break
                    chunk_file.write(data)
                    hasher.update(data)
                    written += read_sz






    
    





# Práctica PUT - Transferencia de Archivos

Este proyecto contiene scripts para la transferencia de archivos usando el método PUT.

## Archivos incluidos

- `ProcesoPut.py` - Script principal para transferir archivos
- `ProcesoPut_chunks_pequeños.py` - Versión con chunks pequeños
- `FuncionesSever.py` - Funciones del servidor
- `calcular_tamaño.py` - Utilidad para calcular tamaño de archivos
- `generar_archivo_128mb.py` - Generador de archivo de prueba
- `generar_archivo_128mb_rapido.py` - Versión rápida del generador

## Uso

1. Para generar un archivo de prueba:
   ```bash
   python generar_archivo_128mb_rapido.py
   ```

2. Para ejecutar la transferencia:
   ```bash
   python ProcesoPut.py
   ```

## Nota sobre archivos grandes

El archivo `ArchivoPrueba.txt` (130 MB) no se incluye en este repositorio debido a las limitaciones de tamaño de GitHub. Puede ser generado usando los scripts incluidos.

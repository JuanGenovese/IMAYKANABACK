import asyncio
import os
import sys

# Añadir el path del proyecto para importar src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.services.storage import storage_service

async def test_upload():
    print("--- Test de Upload a Supabase S3 ---")
    test_content = b"Hola IMAYKANA, esto es un test de S3!"
    file_name = "test_connection.txt"
    
    try:
        print(f"Subiendo {file_name}...")
        url = await storage_service.upload_file(test_content, file_name, content_type="text/plain")
        print(f"¡Éxito! Archivo subido.")
        print(f"URL: {url}")
    except Exception as e:
        print(f"Error al subir: {e}")

if __name__ == "__main__":
    asyncio.run(test_upload())

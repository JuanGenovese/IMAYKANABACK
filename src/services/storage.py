import aioboto3
from typing import BinaryIO
from src.core.config import settings

class StorageService:
    def __init__(self):
        self.session = aioboto3.Session()
        self.bucket_name = settings.S3_NAME
        self.endpoint_url = settings.S3_ENDPOINT_URL
        self.access_key = settings.S3_ACCESS_KEY_ID
        self.secret_key = settings.S3_SECRET_ACCESS_KEY
        self.region = settings.S3_REGION

    async def upload_file(self, file: BinaryIO, file_name: str, content_type: str = "image/jpeg") -> str:
        """
        Sube un archivo al bucket configurado y devuelve la URL pública.
        """
        async with self.session.client(
            "s3",
            endpoint_url=self.endpoint_url,
            aws_access_key_id=self.access_key,
            aws_secret_access_key=self.secret_key,
            region_name=self.region
        ) as s3:
            await s3.put_object(
                Bucket=self.bucket_name,
                Key=file_name,
                Body=file,
                ContentType=content_type
            )
            
            # Construir la URL pública (Esto puede variar según la config del bucket)
            # Para Supabase S3, la URL suele seguir este patrón:
            # {PROJECT_URL}/storage/v1/object/public/{BUCKET}/{FILE_NAME}
            return f"{settings.SUPABASE_PROJECT_URL}/storage/v1/object/public/{self.bucket_name}/{file_name}"

storage_service = StorageService()

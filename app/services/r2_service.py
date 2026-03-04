import boto3
from app.core.config import settings

def get_r2_client():
    return boto3.client(
        "s3",
        endpoint_url=settings.R2_ENDPOINT_URL,
        aws_access_key_id=settings.R2_ACCESS_KEY_ID,
        aws_secret_access_key=settings.R2_SECRET_ACCESS_KEY,
        region_name="auto" # R2 lo gestiona automáticamente
    )

def upload_image_to_r2(image_content: bytes, file_name: str) -> str:
    client = get_r2_client()
    # Subimos el archivo al bucket
    client.put_object(
        Bucket=settings.R2_BUCKET_NAME,
        Key=file_name,
        Body=image_content,
        ContentType="image/png"
    )
    # Retornamos la URL pública para guardarla en la BD
    return f"{settings.R2_PUBLIC_URL}/{file_name}"
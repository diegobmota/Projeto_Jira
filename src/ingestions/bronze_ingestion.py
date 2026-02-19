
from datetime import datetime
import os
from azure.storage.blob import BlobServiceClient
from azure.identity import ClientSecretCredential
from dotenv import load_dotenv

load_dotenv()

def ingest_bronze():

    credential = ClientSecretCredential(
        tenant_id=os.getenv("AZURE_TENANT_ID"),
        client_id=os.getenv("AZURE_CLIENT_ID"),
        client_secret=os.getenv("AZURE_CLIENT_SECRET")
    )

    blob_service_client = BlobServiceClient(
        account_url=os.getenv("ACCOUNT_URL"),
        credential=credential
    )

    blob_client = blob_service_client.get_blob_client(
        container=os.getenv("CONTAINER_NAME"),
        blob=os.getenv("BLOB_NAME")
    )

    raw_bytes = blob_client.download_blob().readall()

    # Timestamp de ingestão
    now = datetime.now()
    ingestion_date = now.strftime("%Y-%m-%d")
    ingestion_time = now.strftime("%H%M%S")

    # Pasta particionada
    bronze_folder = f"data/bronze/ingestion_date={ingestion_date}"
    os.makedirs(bronze_folder, exist_ok=True)

    bronze_path = f"{bronze_folder}/jira_raw_{ingestion_time}.json"

    with open(bronze_path, "wb") as f:
        f.write(raw_bytes)

    print(f"Bronze salvo em: {bronze_path}")

    return bronze_path
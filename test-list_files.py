from azure.identity import ClientSecretCredential
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import os

load_dotenv()

credential = ClientSecretCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    client_id=os.getenv("AZURE_CLIENT_ID"),
    client_secret=os.getenv("AZURE_CLIENT_SECRET")
)

blob_service_client = BlobServiceClient(
    account_url=os.getenv("ACCOUNT_URL"),
    credential=credential
)

try:
    containers = blob_service_client.list_containers()
    print("✅ Conectado com sucesso! Containers disponíveis:")
    for container in containers:
        print("-", container.name)
except Exception as e:
    print("❌ Erro ao conectar no Azure Blob:")
    print(e)

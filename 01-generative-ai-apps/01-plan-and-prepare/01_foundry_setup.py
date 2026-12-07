import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

endpoint = os.getenv("PROJECT_ENDPOINT")
if not endpoint:
    raise ValueError("PROJECT_ENDPOINT is missing. Add it to your .env file.")

with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=endpoint, credential=credential) as project_client,
):
    print("Connected to Microsoft Foundry")
    for deployment in project_client.deployments.list():
        print("Deployed model:", deployment.name)
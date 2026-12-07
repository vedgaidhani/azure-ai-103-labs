# Module 1: Plan and Prepare to Develop a Solution on Azure

## Objective
Set up a Microsoft Foundry workspace, deploy a generative AI model (`gpt-4.1-mini`), and connect to the project programmatically from a local Python environment using keyless authentication.

---

## Key Concepts Learned

* **Microsoft Foundry Architecture:** A Foundry resource hosts models and tools, while a **Project** organizes deployments, endpoints, and evaluation data for a specific application.
* **Project Endpoint vs. Azure OpenAI Endpoint:**
  * **Project Endpoint** (`https://<resource>.services.ai.azure.com/api/projects/<project>`) is used with `AIProjectClient` in the `azure-ai-projects` SDK to manage project resources, deployments, and agents.
  * **Azure OpenAI Endpoint** is used for direct OpenAI-compatible inference calls.
* **Keyless Authentication (`DefaultAzureCredential`):** Authenticates locally via Azure CLI (`az login`) during development without hardcoding API keys in source code, and seamlessly transitions to Managed Identity in production.
* **Secret Management:** Store sensitive values like `PROJECT_ENDPOINT` in a local `.env` file loaded via `python-dotenv`, exclude `.env` in `.gitignore`, and commit only `.env.example` as a safe template.
* **Cost Awareness (Azure for Students):**
  * **Global Standard** model deployments are pay-per-token and incur $0 idle cost when no requests are sent.
  * Paid tiers of services like Azure AI Search or Provisioned Throughput Units (PTUs) bill hourly and should be deleted when not in use.

---

## Local Setup & Commands

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
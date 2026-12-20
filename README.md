# Azure AI-103: Hands-On Labs & Engineering Notes

![Certification](https://img.shields.io/badge/Certification-Azure%20AI--103-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Microsoft%20Foundry-5C2D91?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Progress](https://img.shields.io/badge/Learning%20Path%201-6%2F6%20Completed-2EA043?style=flat-square)

Hands-on Python implementations, SDK experiments, and architecture notes built while preparing for the **Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103)** certification.

This repository focuses on building cloud-connected Generative AI applications with **Microsoft Foundry**, the **OpenAI Responses API**, built-in tools, **Responsible AI Guardrails**, and keyless **Microsoft Entra ID** authentication.

---

## Certification Progress Tracker

### Learning Path 1: Develop Generative AI Apps in Azure (`Completed`)

| Module | Topic | Status | Folder |
| :--- | :--- | :---: | :--- |
| **01** | Plan and Prepare to Develop an AI Solution on Azure | Completed | [`01-plan-and-prepare`](./01-generative-ai-apps/01-plan-and-prepare) |
| **02** | Select, Deploy, and Evaluate Microsoft Foundry Models | Completed | [`02-select-deploy-evaluate`](./01-generative-ai-apps/02-select-deploy-evaluate) |
| **03** | Create a Generative AI Chat App (Responses API) | Completed | [`03-chat-app-responses-api`](./01-generative-ai-apps/03-chat-app-responses-api) |
| **04** | Develop Generative AI Apps That Use Tools | Completed | [`04-apps-with-tools`](./01-generative-ai-apps/04-apps-with-tools) |
| **05** | Optimize Model Performance (Prompting, RAG & Fine-Tuning) | Completed* | [`04b-finetune-model`](./01-generative-ai-apps/04b-finetune-model) |
| **06** | Implement a Responsible Generative AI Solution (Guardrails) | Completed | [`06-responsible-ai-guardrails`](./01-generative-ai-apps/06-responsible-ai-guardrails) |

> \* **Module 5 Note:** Live fine-tuning deployment was skipped due to Azure for Students region and subscription quota limits. Completed via local `.jsonl` dataset inspection (`travel-finetune-hotel.jsonl`) and system-instruction boundary benchmarking on `gpt-4.1-mini`.

### Upcoming Learning Paths

| Learning Path | Focus Area | Status |
| :--- | :--- | :---: |
| **Learning Path 2** | Develop AI Agents on Azure | Up Next |
| **Learning Path 3** | Develop Natural Language Solutions in Azure | Planned |
| **Learning Path 4** | Develop Computer Vision & Information Extraction Solutions | Planned |

---

## Repository Structure

```text
azure-ai-103-labs/
├── 01-generative-ai-apps/
│   ├── 01-plan-and-prepare/
│   │   ├── 01_foundry_setup.py           # Connects to Microsoft Foundry & lists deployed models
│   │   └── notes.md                      # Foundry architecture concepts & troubleshooting log
│   ├── 02-select-deploy-evaluate/
│   │   └── notes.md                      # Model comparisons, deployments & evaluation criteria
│   ├── 03-chat-app-responses-api/
│   │   ├── chat_app.py                   # Interactive chat client using the Responses API
│   │   ├── chat_async.py                 # Asynchronous chat implementation with Entra ID auth
│   │   └── notes.md                      # Responses API, system instructions & state handling
│   ├── 04-apps-with-tools/
│   │   ├── tools_app.py                  # Tool-augmented app integrating built-in Foundry tools
│   │   └── notes.md                      # Tool calling patterns (web_search & file_search)
│   ├── 05-finetune-model/
│   │   ├── travel-finetune-hotel.jsonl   # Supervised fine-tuning dataset (system/user/assistant)
│   │   └── notes.md                      # Prompting vs. RAG vs. Fine-Tuning & Rome benchmark
│   └── 06-responsible-ai-guardrails/
│       └── notes.md                      # Map/Measure/Mitigate/Manage & custom Guardrails lab
├── .env.example                          # Safe environment variable template
├── .gitignore                            # Excludes .venv, .env, and Python cache files
├── README.md
└── requirements.txt                      # Python dependencies
```

---

## Tech Stack & Engineering Practices

| Category | Details |
| :--- | :--- |
| **Cloud & AI Platform** | Microsoft Foundry, Azure OpenAI (`gpt-4.1-mini`) |
| **Language & SDKs** | Python 3.10+, `azure-ai-projects`, `azure-identity`, `openai`, `python-dotenv` |
| **Core Capabilities** | Responses API (sync & async), built-in tools (`web_search`, `file_search`), SFT dataset design (`.jsonl`), Foundry Guardrails |
| **Authentication** | Keyless Microsoft Entra ID via `DefaultAzureCredential` and Azure CLI (`az login`) — no hardcoded API keys |
| **Cost & Governance** | Budget-aware deployments on Azure for Students, avoiding idle Standard fine-tuning hosting and PTU billing |

---

## Local Setup

### Prerequisites

* Python 3.10 or higher
* Azure CLI installed and configured
* An active Azure subscription with a Microsoft Foundry project and deployed model (e.g., `gpt-4.1-mini`)

### 1. Clone the Repository

```powershell
git clone [https://github.com/vedgaidhani/azure-ai-103-labs.git](https://github.com/vedgaidhani/azure-ai-103-labs.git)
cd azure-ai-103-labs
```

### 2. Create and Activate a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

*(If PowerShell blocks script execution, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once.)*

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env` in the repository root and add your Microsoft Foundry project endpoint:

```env
PROJECT_ENDPOINT=https://<your-resource>[.services.ai.azure.com/api/projects/](https://.services.ai.azure.com/api/projects/)<your-project>
MODEL_DEPLOYMENT_NAME=gpt-4.1-mini
```

### 5. Authenticate with Azure

```powershell
az login
```

### 6. Run the Lab Scripts

```powershell
# Module 1: Verify Foundry connection and list deployments
python 01-generative-ai-apps/01-plan-and-prepare/01_foundry_setup.py

# Module 3: Run the Responses API chat app (sync or async)
python 01-generative-ai-apps/03-chat-app-responses-api/chat_app.py
python 01-generative-ai-apps/03-chat-app-responses-api/chat_async.py

# Module 4: Run the tool-augmented app
python 01-generative-ai-apps/04-apps-with-tools/tools_app.py
```

---

## Author

**Vedant Gaidhani** — Pursuing BCA & building cloud-connected Generative AI applications on Microsoft Azure.

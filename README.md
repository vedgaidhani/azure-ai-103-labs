````markdown
# Azure AI-103: Hands-On Labs & Implementations

Hands-on Python implementations, SDK exercises, and engineering notes built while preparing for the **Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103)** certification.

This repository covers cloud-connected Generative AI applications built with **Microsoft Foundry**, the **Responses API**, tool integration, Responsible AI guardrails, and keyless **Microsoft Entra ID** authentication.

---

## Progress Tracker

### Learning Path 1: Develop Generative AI Apps in Azure — Completed (6/6)

| Module | Topic | Status | Path |
| :--- | :--- | :--- | :--- |
| 01 | Plan and Prepare to Develop an AI Solution on Azure | Completed | [`01-plan-and-prepare`](./01-generative-ai-apps/01-plan-and-prepare) |
| 02 | Select, Deploy, and Evaluate Microsoft Foundry Models | Completed | [`02-select-deploy-evaluate`](./01-generative-ai-apps/02-select-deploy-evaluate) |
| 03 | Create a Generative AI Chat App | Completed | [`03-chat-app`](./01-generative-ai-apps/03-chat-app) |
| 04 | Develop Generative AI Apps That Use Tools | Completed | [`04-tools-app`](./01-generative-ai-apps/04-tools-app) |
| 05 | Optimize Generative AI Model Performance (Prompting, RAG & Fine-Tuning) | Completed* | [`04b-finetune-model`](./01-generative-ai-apps/04b-finetune-model) |
| 06 | Implement a Responsible Generative AI Solution (Guardrails) | Completed | [`06-responsible-ai-guardrails`](./01-generative-ai-apps/06-responsible-ai-guardrails) |

> \* **Module 5 Note:** Live fine-tuning deployment was skipped due to Azure for Students region and subscription quota limits. Completed via local `.jsonl` dataset analysis (`travel-finetune-hotel.jsonl`) and system-instruction boundary benchmarking on `gpt-4.1-mini`.

### Learning Path 2: Develop AI Agents on Azure — Up Next

| Focus Area | Status |
| :--- | :--- |
| Microsoft Foundry Agent Service, multi-tool orchestration & multi-agent workflows | Up Next |

---

## Repository Structure

```text
azure-ai-103-labs/
├── 01-generative-ai-apps/
│   ├── 01-plan-and-prepare/
│   │   ├── 01_foundry_setup.py           # Connects to Microsoft Foundry & lists deployed models
│   │   └── notes.md                      # Architecture concepts & setup troubleshooting log
│   ├── 02-select-deploy-evaluate/
│   │   └── notes.md                      # Model benchmarks, deployments & synthetic evaluation
│   ├── 03-chat-app/
│   │   └── ...                           # Foundry chat app using Entra ID & Responses API
│   ├── 04-tools-app/
│   │   └── ...                           # Tool-augmented flows (web_search & file_search)
│   ├── 04b-finetune-model/
│   │   ├── travel-finetune-hotel.jsonl   # Supervised fine-tuning dataset sample
│   │   └── notes.md                      # Prompting vs. RAG vs. Fine-Tuning & Rome benchmark
│   └── 06-responsible-ai-guardrails/
│       └── notes.md                      # Map-Measure-Mitigate-Manage & custom guardrail lab
├── .env.example                          # Safe environment variable template
├── .gitignore                            # Excludes .venv, .env, and Python cache files
├── README.md
└── requirements.txt                      # Project dependencies
```

---

## Tech Stack

* **Cloud & AI Platform:** Microsoft Foundry, Azure OpenAI (`gpt-4.1-mini`), Azure AI Content Safety (Foundry Guardrails)
* **Language & SDKs:** Python 3.10+, `azure-ai-projects`, `azure-identity`, `openai`, `python-dotenv`
* **APIs & Capabilities:** Responses API, built-in tools (`web_search`, `file_search`), model evaluation, supervised fine-tuning dataset design (`.jsonl`), content filtering & Prompt Shields
* **Authentication:** Keyless Microsoft Entra ID authentication via `DefaultAzureCredential` and Azure CLI (`az login`)

---

## Key Engineering Takeaways

* **Keyless Auth First:** All local scripts authenticate with `DefaultAzureCredential` via Azure CLI rather than hardcoding API keys.
* **Optimization Order:** Start with prompt engineering for tone/format, add RAG for external/live facts, and reserve fine-tuning for strict behavioral consistency or lower prompt-token overhead at scale.
* **Cost & Quota Awareness:** On Azure for Students, model availability and fine-tuning depend on both Azure Policy allowed regions and per-model subscription quotas. When testing fine-tuned models, use the **Developer** tier (24-hour auto-delete, pay-per-token) instead of **Standard** hosting to avoid idle hourly charges.
* **Defense in Depth for Responsible AI:** Follow the iterative **Map → Measure → Mitigate → Manage** lifecycle and stack controls across Model, Safety System (Guardrails, Prompt Shields, Custom Blocklists), Metaprompt/Grounding, and UX layers—tuning input and output thresholds independently to balance safety against false positives.

---

## Local Setup

### Prerequisites
* Python 3.10+
* Azure CLI installed and configured
* An active Azure subscription with a Microsoft Foundry project and a deployed model (e.g., `gpt-4.1-mini`)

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
Copy `.env.example` to `.env` in the repository root and add your Microsoft Foundry Project endpoint:

```env
PROJECT_ENDPOINT=https://<your-resource>[.services.ai.azure.com/api/projects/](https://.services.ai.azure.com/api/projects/)<your-project>
MODEL_DEPLOYMENT_NAME=gpt-4.1-mini
```

### 5. Authenticate with Azure
```powershell
az login
```

### 6. Run Module 1 Verification
```powershell
python 01-generative-ai-apps/01-plan-and-prepare/01_foundry_setup.py
```

**Expected Output:**
```text
Connected to Microsoft Foundry
Deployed model: gpt-4.1-mini
```
````

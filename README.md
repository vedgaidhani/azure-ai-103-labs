# Azure AI-103: Hands-On Labs & Implementations

Hands-on code implementations, SDK exercises, and engineering notes while preparing for the **Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103)** certification.

This repository focuses on building cloud-connected Generative AI applications with **Microsoft Foundry**, Python, and keyless Azure authentication.

---

## Progress Tracker

| Module | Topic | Status | Path |
| :--- | :--- | :--- | :--- |
| 01 | Plan and Prepare to Develop a Solution on Azure | Completed | [`01-plan-and-prepare`](./01-generative-ai-apps/01-plan-and-prepare) |
| 02 | Select, deploy, and evaluate Microsoft Foundry models | Completed | [`Select, deploy, and evaluate Microsoft Foundry models`]|
| 03 | Create a generative AI chat app | Completed | [`Create a generative AI chat app`]|

---

## Repository Structure

```text
Az-Ai-103/
├── 01-generative-ai-apps/
│   └── 01-plan-and-prepare/
│       ├── 01_foundry_setup.py   # Connects to Microsoft Foundry & lists deployed models
│       └── notes.md              # Architecture concepts & troubleshooting log
├── .env.example                  # Safe environment variable template
├── .gitignore                    # Excludes .venv, .env, and Python cache files
├── README.md
└── requirements.txt              # Project dependencies
Tech Stack
Cloud & AI Platform: Microsoft Foundry, Azure OpenAI (gpt-4.1-mini)

Language & SDKs: Python, azure-ai-projects, azure-identity, python-dotenv

Authentication: Keyless authentication via DefaultAzureCredential and Azure CLI (az login)

Local Setup
Prerequisites
Python 3.10+

Azure CLI installed and configured

An active Azure subscription with a Microsoft Foundry project and deployed model

1. Clone the Repository
PowerShell
git clone [https://github.com/vedgaidhani/azure-ai-103-labs.git](https://github.com/vedgaidhani/azure-ai-103-labs.git)
cd Az-Ai-103
2. Create and Activate a Virtual Environment
PowerShell
python -m venv .venv
.\.venv\Scripts\activate
(If PowerShell blocks script execution, run Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser once.)

3. Install Dependencies
PowerShell
pip install -r requirements.txt
4. Configure Environment Variables
Copy .env.example to .env in the repository root and add your Microsoft Foundry Project endpoint:

Code snippet
PROJECT_ENDPOINT=https://<your-resource>[.services.ai.azure.com/api/projects/](https://.services.ai.azure.com/api/projects/)<your-project>
5. Authenticate with Azure
PowerShell
az login
6. Run Module 1
PowerShell
python 01-generative-ai-apps/01-plan-and-prepare/01_foundry_setup.py
Expected Output:

Plaintext
Connected to Microsoft Foundry
Deployed model: gpt-4.1-mini

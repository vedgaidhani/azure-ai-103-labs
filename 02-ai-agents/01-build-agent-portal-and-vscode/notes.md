# Learning Path 2 — Module 1: Build AI Agents with Portal & VS Code (`01-build-agent-portal-and-vscode`)

> **Lab Note:** Built and configured `it-support-agent` in the **New Microsoft Foundry** portal using my active `gpt-4.1-mini` deployment, connected it to VS Code via the **Foundry Toolkit**, and invoked it programmatically from Python (`agent_with_functions.py`) using keyless Microsoft Entra ID authentication.

---

## Why Foundry Agents Differ from Basic Chat Apps

In Learning Path 1, every Python script had to send system instructions, tool schemas, and state manually on each API call. With **Microsoft Foundry Agent Service**, the agent lives as a reusable cloud object:

* **Define once, call anywhere:** You configure the model, instructions, and built-in tools once in the portal or VS Code, then reference that agent by name from any client app.
* **Autonomous tool routing:** Instead of hardcoding `if/else` logic for every question, the agent decides on its own whether to reply directly, query indexed documents, or execute Python code in a sandbox.

---

## Agent Configuration (`it-support-agent`)

| Component | Configuration Used | Purpose |
| :--- | :--- | :--- |
| **Model** | `gpt-4.1-mini` (existing deployment) | Handles reasoning, policy Q&A, and tool selection without consuming extra quota |
| **File Search** | `IT_Policy.txt` (uploaded & indexed) | Grounded RAG lookup for unstructured company IT policies (password resets, software requests, lost devices) |
| **Code Interpreter** | `system_performance.csv` (attached to sandbox) | Runs Python calculations on structured metrics (CPU spikes > 80%, min/max/avg disk usage, correlations) and generates `.png` charts |

---

## Portal → VS Code → Python Workflow

1. **Portal Build & Playground Test:** Created `it-support-agent` in the New Foundry experience, attached both tools and sample files, and verified grounded policy lookups plus chart generation.
2. **Foundry Toolkit for VS Code:** Installed the extension, signed in to Azure, set my active Foundry project as default, and opened `it-support-agent` directly inside VS Code's **Agent Builder** playground under **Prompt Agents**.
3. **Python Client Integration (`agent_with_functions.py`):**
   * Authenticated with keyless Entra ID via `DefaultAzureCredential()` and `AIProjectClient`.
   * Connected to the cloud agent through the Responses API by passing `extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}}`.
   * Tested multi-tool prompts from the terminal and saved generated charts automatically into `agent_outputs/`.

---

## Real-World Troubleshooting & Exam Takeaways (AI-103)

* **Tool routing still depends on clear prompts:** In the portal playground, `gpt-4.1-mini` initially skipped Code Interpreter and asked me to upload `system_performance.csv` even though it was attached. Explicitly instructing it to inspect its sandbox workspace directory triggered Code Interpreter cleanly and produced the `.png` chart.
* **Pick the right tool for the file type:**
  * Use **File Search** for unstructured text documents (policies, manuals, PDFs).
  * Use **Code Interpreter** for structured tabular data (`.csv`, math, statistics, and downloadable visual plots).
* **Project Endpoint fallback:** When right-clicking a project in VS Code doesn't expose **Copy Endpoint**, grab the `https://<resource>.services.ai.azure.com/api/projects/<project>` endpoint directly from the project's Home / Overview page in the Foundry web portal.
* **Keep `agent_reference` clean:** Calling an existing Foundry agent via `agent_reference` keeps instructions and tool definitions centralized in Azure instead of duplicating them across client scripts.

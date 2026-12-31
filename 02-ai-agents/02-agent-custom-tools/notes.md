# Learning Path 2 — Module 2: Develop AI Agents with Custom Tools (`02-agent-custom-tools`)

> **Lab Note:** Built `astronomy-agent` in Python using Microsoft Foundry Agent Service and `FunctionTool` definitions so the agent can dynamically invoke local Python functions for astronomical event lookup, telescope cost estimation, and report file generation.

---

## Built-In Tools (M1) vs. Custom Function Tools (M2)

* **Built-In Tools (File Search, Code Interpreter):** Executed inside Microsoft's managed cloud sandbox.
* **Custom Function Tools (`FunctionTool`):** Defined with JSON schemas (`name`, `description`, `parameters`, `strict=True`). The Foundry model decides *when* to call a tool and generates structured JSON arguments, while **local Python code executes the function** and returns `FunctionCallOutput` back to the conversation.

---

## Custom Functions Implemented (`functions.py` & `agent.py`)

| Function Name | Purpose | Execution Flow |
| :--- | :--- | :--- |
| `next_visible_event` | Looks up the next visible astronomical event for a given continent | Model extracts `location` → Python checks `EVENTS` against current date and returns JSON |
| `calculate_observation_cost` | Computes telescope rental cost by tier, hours, and priority | Model extracts `telescope_tier`, `hours`, and `priority` → Python returns calculated cost |
| `generate_observation_report` | Writes a formatted observation summary to a local `report-*.txt` file | Model passes event, cost, and observer details → Python writes file locally and confirms |

---

## Key Implementation & Debugging Takeaways (AI-103)

* **Client & Auth Setup:** Used keyless Entra ID authentication via `DefaultAzureCredential()`, `AIProjectClient`, and `project_client.get_openai_client()` with `PROJECT_ENDPOINT` (`services.ai.azure.com/api/projects/...`) and `MODEL_DEPLOYMENT_NAME="gpt-4.1-mini"`.
* **Function Calling Loop:** Checked `response.output` for items where `item.type == "function_call"`, unpacked `json.loads(item.arguments)` into the matching Python function, appended `FunctionCallOutput(type="function_call_output", call_id=item.call_id, output=result)`, and sent `input_list` back via `openai_client.responses.create(...)`.
* **Lifecycle Cleanup:** Called `project_client.agents.delete_version(...)` on exit (`quit`) so temporary agent versions do not clutter the Foundry project.
* **Troubleshooting Caught:**
  * Removed placeholder `< >` angle brackets around `PROJECT_ENDPOINT` in `.env` and matched `MODEL_DEPLOYMENT_NAME` to the active `gpt-4.1-mini` deployment.
  * Fixed Python indentation on the `with (...)` context manager block inside `main()` so local variables (`project_endpoint`, `model_deployment`) stayed in scope.

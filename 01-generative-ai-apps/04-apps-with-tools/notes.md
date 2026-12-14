# Azure AI-103 — Module 4 Lab Notes: Built-in Tools (Web Search & File Search)

Personal notes from running the Module 4 lab (`tools-app.py`) in the `mslearn-ai-studio` repo. The goal here was to hook up an Azure OpenAI model using the Responses API so it can automatically pick between searching the live web and searching my own local PDF files.

---

## Setup & Project Location

* **Lab Path:** `mslearn-ai-studio/labfiles/tools/python/tools-app/`
* **Main Script:** `tools-app.py`
* **Auth Method:** Entra ID via `DefaultAzureCredential` (no hardcoded API keys, just endpoint + deployment name in `.env`).

---

## How the Two Tools Actually Work

When I send a prompt, the model decides which tool makes sense to call:

### 1. Web Search (`web_search`)
* Pulls fresh information from the public internet.
* Useful for general or live questions that aren't covered in local company docs.

### 2. File Search (`file_search`)
At first, I was confused about where `file_search` was actually pulling data from since I hadn't manually uploaded anything. Turns out, the files are already sitting locally inside the `brochures/` folder right next to `tools-app.py`:

* `Dubai Brochure.pdf`
* `Las Vegas Brochure.pdf`
* `London Brochure.pdf`
* `New York Brochure.pdf`
* `San Francisco Brochure.pdf`
* Margie's Travel company brochure PDF

### What happens under the hood when the script runs
1. **Scan & Upload:** The script uses `glob` to grab all 6 PDFs from the `brochures/` folder and uploads them to Azure automatically (`upload_and_poll`).
2. **Vector Store Creation:** Azure breaks the PDFs into smaller text chunks, converts them into searchable mathematical representations (embeddings), and indexes them inside a **Vector Store**.
3. **Targeted Retrieval:** When I asked about hotels Margie's Travel offers in San Francisco, the AI didn't read every PDF top-to-bottom or touch the live web. It queried the vector store, grabbed only the relevant snippets (*The Lombard Hotel* and *The Wharf Hotel*), and generated the answer strictly from those chunks.
4. **Adding Custom Files:** Dropping any other supported PDF into the `brochures/` folder and re-running the script will automatically index it too.

---

## Auth Issue I Hit (and How I Fixed It)

When I first ran `python tools-app.py`, it

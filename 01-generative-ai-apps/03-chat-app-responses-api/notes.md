# AI-103 — LP1 Module 3: Build a Generative AI Chat App

**Date:** December 2026  
**Stack:** Python, OpenAI Python SDK (`OpenAI` / `AsyncOpenAI`), Azure Identity (`DefaultAzureCredential`), Microsoft Foundry (Azure OpenAI Endpoint), `python-dotenv`

---

## 1. Authentication & Setup
* **Keyless Auth (Best Practice):** Instead of hardcoding API keys, use Microsoft Entra ID via `DefaultAzureCredential` and `get_bearer_token_provider` with the scope `"https://ai.azure.com/.default"`.
* **Environment Variables (`.env`):** Store `AZURE_OPENAI_ENDPOINT` and `MODEL_DEPLOYMENT` in `.env` and load them with `load_dotenv()`. Never commit `.env` to Git.
* **Client Initialization (Sync):**
  ```python
  from openai import OpenAI
  from azure.identity import DefaultAzureCredential, get_bearer_token_provider

  token_provider = get_bearer_token_provider(
      DefaultAzureCredential(), "[https://ai.azure.com/.default](https://ai.azure.com/.default)"
  )
  openai_client = OpenAI(
      base_url=azure_openai_endpoint,
      api_key=token_provider
  )
  ```

---

## 2. Chat Completions API vs. Responses API

| Feature | Chat Completions API | Responses API |
| :--- | :--- | :--- |
| **State Management** | **Stateless** — treats every prompt as a fresh conversation unless you manually resend the full message history each turn. | **Stateful (built-in)** — server tracks conversation context automatically when you pass `previous_response_id`. |
| **System & User Prompt** | Passed inside a `messages=[...]` list with `role` and `content`. | Passed cleanly using `instructions="..."` (system prompt) and `input="..."` (user prompt). |
| **Reading Output** | `response.choices[0].message.content` | `response.output_text` |

**Analogy:** A stateless call is like a regular web search—every query starts from scratch with zero memory of your previous query.

---

## 3. Adding Conversational Memory (`previous_response_id`)
To let the chatbot remember previous turns in the Responses API:
1. Initialize `last_response_id = None` **outside** (directly above) the `while True:` loop so it does not reset on every turn.
2. Pass `previous_response_id=last_response_id` inside `openai_client.responses.create(...)`.
3. Update `last_response_id = response.id` after receiving each reply.

```python
# Track responses (MUST be initialized outside the loop)
last_response_id = None

while True:
    input_text = input('\nEnter a prompt (or type "quit" to exit): ')
    if input_text.lower() == "quit":
        break

    response = openai_client.responses.create(
        model=model_deployment,
        instructions="You are a helpful AI assistant.",
        input=input_text,
        previous_response_id=last_response_id
    )
    print(response.output_text)
    last_response_id = response.id
```

---

## 4. Streaming Responses
Instead of waiting for the entire answer to generate, set `stream=True` to print tokens as they arrive:
* `event.type == "response.output_text.delta"` → Print `event.delta` incrementally (`end=""`, `flush=True`).
* `event.type == "response.completed"` → Capture `last_response_id = event.response.id` to preserve memory.

```python
stream = openai_client.responses.create(
    model=model_deployment,
    instructions="You are a helpful AI assistant.",
    input=input_text,
    previous_response_id=last_response_id,
    stream=True
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        last_response_id = event.response.id
print()
```

---

## 5. Synchronous (`chat-app.py`) vs. Asynchronous (`chat-async.py`)

| Aspect | Synchronous (`chat-app.py`) | Asynchronous (`chat-async.py`) |
| :--- | :--- | :--- |
| **Behavior While Waiting** | **Blocking** — pauses your local app completely until the API reply returns. | **Non-blocking** — frees up the thread to handle other work or users while waiting for the network response. |
| **Client & Auth Imports** | `OpenAI`, `azure.identity` | `asyncio`, `AsyncOpenAI`, `azure.identity.aio` |
| **Syntax** | `def main()`, `for event in stream:` | `async def main()`, `await`, `async for event in stream:`, `asyncio.run(main())` |
| **Best Use Case** | Simple scripts, learning, single-user CLI tools. | Production apps & multi-user services (like ChatGPT/Gemini) handling concurrent requests without freezing. |

### Key Async Details
* **Where blocking happens:** Synchronous code does **not** overload Microsoft/OpenAI servers—it only blocks your own local program while waiting.
* **Clean Shutdown:** Always close async sessions inside a `finally:` block so Python doesn't raise unclosed-session warnings:
  ```python
  finally:
      if openai_client:
          await openai_client.close()
      if credential:
          await credential.close()
  ```

---

## 6. Debugging & Gotchas Learned
* **`UnboundLocalError: cannot access local variable 'last_response_id'`:** Happens if `last_response_id` is referenced inside the loop without initializing `last_response_id = None` before `while True:`.
* **`IndentationError` after `finally:`:** A `finally:` block cannot be empty (comments alone don't count); it needs at least one indented statement like `await openai_client.close()`.
* **Running from the wrong directory:** Activate `.venv` and `cd` into the folder containing the script before running `python chat-app.py` or `python chat-async.py`.
* **Git workflow:** Copy finalized scripts into the personal `Az-Ai-103` repo folder (excluding `.env`) before running `git add`, `git commit`, and `git push`.

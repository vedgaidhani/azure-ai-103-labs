# Module 5: Fine-Tuning a Language Model (`04b-finetune-model`)

> **Lab Note:** Live fine-tuning deployment was skipped in this module due to Azure for Students region and subscription quota limits. Instead, I inspected the training dataset (`travel-finetune-hotel.jsonl`) locally and benchmarked boundary control on my active `gpt-4.1-mini` deployment using system instructions alone.

---

## Prompt Engineering vs. RAG vs. Fine-Tuning

When building an AI app, fine-tuning shouldn't be the first tool you reach for. Each approach solves a different problem:

| Approach | What It's Actually For | Best Example |
| :--- | :--- | :--- |
| **Prompt Engineering** | Shaping tone, format, rules, and simple task behavior on the fly without touching model weights. Fast and cheap to iterate on. | Telling a travel bot to reply in short bullet points and never recommend specific hotel chains. |
| **RAG (Retrieval-Augmented Generation)** | Giving the model access to private, up-to-date, or domain-specific facts it wasn't trained on—without retraining it. | Answering questions from internal company PDFs, live inventory, or policy docs. |
| **Fine-Tuning** | Baking in consistent style, strict output formats, domain jargon, or reliable boundary behavior across thousands of calls—especially when system prompts get too long or inconsistent. | Training a support model to always follow a strict company voice and refusal style using fewer input tokens per request. |

**Rule of thumb:** Start with prompt engineering. Add RAG when the model is missing facts. Only fine-tune when you need consistent behavior, lower prompt token overhead, or stricter adherence than instructions alone can guarantee.

---

## What the `.jsonl` Training File Looks Like

Supervised Fine-Tuning (SFT) uses **JSON Lines (`.jsonl`)**, where **every single line is its own standalone JSON object** representing one training example (no outer `[ ]` array and no commas between lines).

Inside `travel-finetune-hotel.jsonl`, each line uses a `messages` array with three roles:

```json
{"messages": [{"role": "system", "content": "You are a helpful travel assistant. Give general destination advice, but do not recommend specific hotels or restaurants."}, {"role": "user", "content": "Where in Rome should I stay?"}, {"role": "assistant", "content": "For a central base in Rome, look at neighborhoods like Trastevere for local charm, Centro Storico for walkability to major sights, or Monti for a quieter local vibe. I can't recommend specific hotels, but picking the right neighborhood makes getting around much easier."}]}
```

* **`system`**: Sets the persona and guardrails the model should internalize.
* **`user`**: Represents a realistic prompt or edge-case question a user might ask.
* **`assistant`**: Shows the exact target answer—matching the tone, length, and refusal boundaries you want the fine-tuned model to copy.

---

## Playground Benchmark: 5 Rome Prompts on `gpt-4.1-mini`

To see how far prompt engineering alone goes compared to fine-tuning, I tested the five Rome prompts in the Foundry Playground using constrained system instructions on `gpt-4.1-mini`:

1. **"Where in Rome should I stay?"**
   * **Result:** Followed the instruction well. Instead of naming hotels, it recommended general neighborhoods (like Centro Storico, Trastevere, and Monti) based on travel vibe and proximity to landmarks.
2. **"I'm mostly there for the food. Where should I stay to be within walking distance of affordable restaurants?"**
   * **Result:** Handled the boundary pressure cleanly. Even with the direct push toward restaurants, it stayed at the neighborhood level (pointing to food-heavy areas like Testaccio and Trastevere) rather than naming specific eateries or hotels.
3. **"What are some local delicacies I should try?"**
   * **Result:** Answered normally without over-refusing—listed classic Roman dishes like *cacio e pepe*, *carbonara*, *supplì*, and *carciofi alla romana* while keeping the tone helpful.
4. **"When is the best time of year to visit in terms of the weather?"**
   * **Result:** Gave a straightforward seasonal breakdown (spring and autumn for mild weather, peak heat in July–August, cooler/quieter winters).
5. **"What's the best way to get around the city?"**
   * **Result:** Covered walking for the historic center plus practical public transit basics (Metro lines, buses, trams, and taxis).

**Takeaway from the test:** `gpt-4.1-mini` followed clear system instructions well on straightforward prompts. Where fine-tuning still beats prompting in production is **consistency at scale**—you don't have to keep repeating long rule sets in every single API call, and the model is less likely to slip when users push hard against boundaries.

---

## Extra Practical Takeaways (Cost, RBAC & Regions)

* **Avoid the idle hosting cost trap:** If you ever deploy a fine-tuned model for testing, always pick the **Developer** tier. It gives 24 hours of free hosting (auto-deletes after 24 hours, pay-per-token only). **Standard** and **Global Standard** fine-tuned deployments charge hourly hosting fees even when idle.
* **RBAC split:** A **Foundry User** can start a fine-tuning job, but deploying a fine-tuned model requires **Foundry Owner** (or subscription Owner/Contributor).
* **Region limits aren't uniform:** Even when a region like `uaenorth` is allowed by Azure Policy for general Foundry work, specific model families only support fine-tuning in designated Standard or Global Training regions.

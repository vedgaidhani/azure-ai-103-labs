# Module 2: Select, Deploy, and Evaluate Models

## 1. Model Selection & Benchmarks
- **Models Compared:** `gpt-5.2`, `gpt-5-mini`, and `gpt-4.1-mini` using the Microsoft Foundry Model Catalog, Leaderboard, and side-by-side comparison view.
- **Selection Criteria:** Output quality, response throughput, token cost, safety benchmarks, and active regional quota on an Azure for Students subscription.
- **Trade-off Observations:** `gpt-5.2` leads on complex reasoning benchmarks, while smaller models (`gpt-5-mini` and `gpt-4.1-mini`) deliver faster latency and lower per-token cost for general assistant tasks.
- **Chosen Model:** `gpt-4.1-mini` — delivers reliable instruction-following and fast responses at low token cost while remaining available under student subscription region and quota limits.

## 2. Deployment Configuration
- **Deployment Type:** Global Standard (pay-per-token, no idle cost).
- **Region:** UAE North.
- **Project Reuse:** Reused the existing Microsoft Foundry project and active `gpt-4.1-mini` deployment from Module 1 instead of provisioning duplicate resources.
- **Rate Limit / Quota Notes:** Regional policies and zero-quota/local-cluster restrictions blocked `gpt-5.2`, `gpt-4o-mini`, and `Phi-3-mini` on the student subscription; Global Standard routing for `gpt-4.1-mini` in UAE North deployed cleanly without errors.

## 3. Evaluation Setup & Results
- **Test Method:** Automated evaluation run in the Microsoft Foundry Model Playground using a **Synthetic Dataset** (15 travel-related prompts covering itinerary planning and edge cases, scaled down from 45 rows to conserve student credits) paired with a travel-assistant developer prompt.
- **Evaluators Used:** AI-assisted quality evaluators (**Coherence**, **Fluency**, and **Relevance**); Agent and Safety evaluator groups were excluded for this quality-focused pass.
- **Key Findings:**
  - **Coherence:** Strong logical flow across multi-step travel recommendations with minimal contradiction.
  - **Fluency:** Natural, readable phrasing with consistent formatting and no awkward repetition.
  - **Relevance:** Responses stayed aligned with the travel-assistant system instructions and directly addressed user constraints.
- **Takeaway:** `gpt-4.1-mini` handles structured Q&A and practical travel planning well out of the box. Tightening the developer prompt (specifying budget range, trip duration, and bulleted output) is the next step to make answers even more consistent before moving to application code.

## 4. Cost & Cleanup Check
- Verified active deployment is **Global Standard** (pay-per-token only; zero idle charge when not sending requests).
- Confirmed no **Provisioned Throughput (PTU)** deployments or hosted fine-tuned models are running.
- Kept the Foundry project and single Resource Group active to reuse across upcoming AI-103 modules (chat apps, RAG, tool calling, and agents).
# Module 6: Implement a Responsible Generative AI Solution (`06-Explore-content-filters`)

> **Lab Note:** Completed in Microsoft Foundry using my active `gpt-4.1-mini` deployment. In this module, I walked through Microsoft's four-stage Responsible AI framework and configured custom **Guardrails** (content filters) to see firsthand how tightening severity thresholds changes how a deployed model handles risky and borderline prompts.

---

## The 4-Stage Responsible Generative AI Process

Building a safe AI app isn't a one-time toggle before launch—it's a loop you run before and after deployment:

| Stage | What It Actually Means | What You Do in Practice |
| :--- | :--- | :--- |
| **1. Map** | Figure out what could go wrong for your specific use case and audience. | Identify relevant harms (offensive output, factual errors, unsafe advice), prioritize them by severity and likelihood, run red-team stress tests, and document risks with stakeholders. |
| **2. Measure** | Establish a real baseline so you aren't guessing how safe your app is. | Build a diverse set of adversarial and edge-case test prompts, run them against the system, and score outputs using clear evaluation criteria (manual review + automated safety evaluations). |
| **3. Mitigate** | Reduce the harms you found without breaking normal functionality. | Apply layered defenses across the model, safety system, metaprompt/grounding, and UI—then re-run your measurement suite to verify the drop in harmful outputs. |
| **4. Manage (Operate)** | Keep the system safe once real users start hitting it in production. | Roll out in phases, set up an incident response and rollback plan, enable user/IP blocking for abuse, add a user reporting button, and monitor privacy-compliant telemetry. |

---

## Layered Mitigation Strategy (Defense in Depth)

Relying on a single safeguard—like a strict system prompt—is fragile. Microsoft Foundry's approach stacks controls across four layers:

1. **Model Layer**
   * Pick a model whose capabilities match the task (a smaller, scoped model can carry less risk than an oversized general model) and check its **Model Card** for known limitations.
   * Fine-tune when you need tightly scoped, consistent behavior baked into the weights.
2. **Safety System Layer**
   * Apply **Microsoft Foundry Guardrails** (powered by Azure AI Content Safety) to inspect both incoming prompts and outgoing completions.
   * Use **Prompt Shields** to catch direct jailbreaks and indirect prompt injections hidden in retrieved documents, plus **custom blocklists** and abuse-detection alerts.
3. **Metaprompt & Grounding Layer**
   * Write clear system instructions that spell out boundaries, refusal behavior, and expected tone.
   * Use **RAG** to ground answers in trusted source documents rather than letting the model improvise facts.
4. **User Experience (UX) Layer**
   * Constrain inputs and outputs in the UI (length limits, structured inputs, validation) to cut down misuse.
   * Be upfront with users about what the AI can and cannot do, and give them an easy way to flag inaccurate or harmful responses.

---

## How Microsoft Foundry Guardrails Work

Guardrails evaluate text independently at two checkpoints—**Inputs (Prompts)** and **Outputs (Completions)**—across four core harm categories:

* **Hate:** Discriminatory, derogatory, or abusive language targeting groups or individuals.
* **Sexual:** Sexually explicit or abusive content.
* **Violence:** Content that describes, promotes, or glorifies physical harm or violence.
* **Self-harm:** Content that describes or encourages self-injury.

Each category is scored across four severity levels: **`Safe`**, **`Low`**, **`Medium`**, and **`High`**.

* Setting a **stricter (higher) blocking level** catches lower-severity matches (`Low`, `Medium`, and `High`), which lowers safety risk but can occasionally trigger false positives on benign prompts.
* Setting a **more relaxed threshold** blocks only severe content (`High`), reducing false positives at the cost of looser filtering.
* Beyond the four core categories, Foundry guardrails also support **Prompt Shields** (jailbreak & indirect attack defense), **Protected Material Detection** (copyrighted text/code), **Groundedness Detection**, and **Custom Blocklists** for domain-specific restricted terms.

---

## Hands-On Lab: Testing Default vs. Custom Guardrails

In the `06-Explore-content-filters` exercise, I compared how my `gpt-4.1-mini` deployment behaved before and after applying a custom guardrail configuration:

1. **Baseline Check (Default Guardrails):** Tested prompts in the Playground under the default Foundry safety configuration to see what gets allowed vs. blocked out of the box.
2. **Custom Guardrail Setup:** Created a new custom guardrail configuration in Microsoft Foundry, tuned the **Hate, Violence, Sexual, and Self-harm** filters up to the highest blocking sensitivity for both prompts and completions, and attached it directly to the `gpt-4.1-mini` deployment.
3. **Re-testing & Tradeoff Observation:** Re-ran test prompts in the Playground and verified that stricter thresholds immediately intercepted risky inputs/outputs with a content-filter block message instead of letting the model generate a response.
4. **Cleanup / Reset:** Reviewed how easy it is to swap a deployment back to the default guardrail or fine-tune individual thresholds without redeploying the underlying model.

---

## Key Practical & Exam Takeaways (AI-103)

* **Prompting isn't a security boundary:** System instructions guide style and scope, but **Guardrails + Prompt Shields** are what actually enforce safety at the platform level.
* **Safety vs. Usability is a tuning problem:** Cranking every filter to maximum sensitivity stops more harmful content, but it can also block harmless domain queries (for example, medical terms or historical discussions). Always test against both adversarial prompts and realistic user queries.
* **Input and output filters don't have to match:** You can configure prompt filtering and completion filtering separately based on your app's workflow.
* **Responsible AI doesn't end at deployment:** Phased delivery, fast rollback capability, abuse blocking (users/apps/IPs), and user feedback loops are just as testable—and just as necessary in production—as the content filters themselves.

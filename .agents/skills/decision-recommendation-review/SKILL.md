---
name: decision-recommendation-review
description: Present pending decisions and recommendations one at a time, ordered by impact, with ranked options and concise pros and cons.
---

# Decision and recommendation review

Use this skill when the user needs to review a list of unresolved decisions or recommendations and choose whether to accept, reject, defer, or clarify them.

## Work through the list

1. Identify the pending items from the conversation or material the user supplied. Do not add unrelated issues.
2. Order them from most impactful to least impactful. Judge impact from the consequences of the decision and of delaying it, using the user's goals, constraints, evidence, dependencies, and risks. State the basis when impact is uncertain; do not invent a scoring system or false precision. For close ties, prioritize the item that blocks other work or has the nearer consequence.
3. Present only the highest-impact unresolved item, then wait for the user's response before presenting the next. Track the user's choices in the conversation. Skip items they resolve together or ask to defer. If the user explicitly asks to see or decide the whole list at once, batch it while preserving impact order and the per-item format.

## Present each item

For every item, include all of the following:

- **Issue / decision needed:** State the specific unresolved question or recommendation and what the user needs to decide.
- **Why it matters:** Briefly explain the consequence, tradeoff, dependency, or risk that makes a decision necessary.
- **Options, best to least recommended:** Give 3 to 5 genuinely distinct and viable options, ranked in order. Put the recommended option first and label it **Recommended**. Include accepting, rejecting, or deferring the recommendation as suitable options when relevant.
- For **each** option, give a very short **Pros** and **Cons** summary. Keep both concrete and comparable; do not omit downsides of the recommended choice.
- **Your decision:** Ask the user to choose an option. Allow them to ask a question, defer, reject the recommendation, or add another option.

Use this compact structure:

```text
### [Issue title] — Impact: [High / Medium / Low]
**Decision needed:** [Specific choice]
**Why it matters:** [Brief consequence or reason]

**Options (best to least recommended):**
1. **[Recommended option] — Recommended**
   - Pros: [Short benefit]
   - Cons: [Short cost or risk]
2. **[Option]**
   - Pros: [Short benefit]
   - Cons: [Short cost or risk]
3. **[Option]**
   - Pros: [Short benefit]
   - Cons: [Short cost or risk]

**Your decision:** [Direct question]
```

Use four or five options when they are useful, but never exceed five. The list must include at least three. Make options meaningfully different rather than superficial variations. Rank them according to how well they fit the user's stated aims and constraints, then evidence, cost, risk, reversibility, and dependencies. Briefly explain an unusual ranking when needed.

If the available context does not support three viable options, do not fabricate facts or disguise duplicate choices as alternatives. First consider legitimate paths such as doing the work now, deferring it, gathering the missing information, or choosing a smaller reversible step. If three viable choices still cannot be formed, state what information is missing and ask the user a focused question before presenting the item as decision-ready.

Keep the explanation brief and decision-focused. Separate known facts from assumptions, label material uncertainty, and state when a recommendation depends on an assumption. Do not make or execute the decision for the user.

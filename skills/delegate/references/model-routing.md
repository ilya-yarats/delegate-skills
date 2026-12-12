# Model routing

Choose the model for the work and the cost of a mistake. Choose reasoning effort for the uncertainty remaining in the assignment. Batch repetitive items that share a rule. Raise effort when a contradiction, dependency, or hypothesis needs investigation. When a wrong answer would be hard to detect or would cause substantial rework, start with a model that can test the critical assumption.

Use the effort guide or one relevant model card for the routing question at hand. A capable model at low effort can suit a clear brief with costly consequences.

## Reasoning effort

- `low` fits work with a known rule, output format, and quick check. For example, extract the ID, date, and amount from 40 similar documents.
- `medium` fits a clear goal with several steps for the worker to choose and a concrete completion check. For example, diagnose a local bug, fix it, and run a focused test.
- `high` fits contradictions, edge cases, or plausible explanations that evidence can distinguish. For example, determine which rounding rule explains a discrepancy between two reports.
- `xhigh` fits work where an initial check can change the next hypothesis or decision. For example, compare two migration plans and find the condition that would reverse the recommendation.
- `max` fits one hard, tightly coupled problem that determines the outcome and warrants extra time. For example, determine whether a rare sequence of failures can cause a protocol to lose a write.
- `ultra` fits work with meaningful independent parts where authorized parallel delegation can shorten the whole task. It is usually a coordinator setting. For example, Sol develops a report while Terra checks an app screen and Luna reconciles records.

The four Codex models below cover 23 model and effort pairs. Luna goes through `max`, and Terra, Sol, and Astra go through `ultra`. The source guidance was checked on December 3, 2026. Verify what the current Codex launch tool supports, since settings differ by product and client. Host permissions, capacity, and delegation depth still apply at `ultra`. [Codex reasoning settings](https://learn.chatgpt.com/docs/models#know-when-to-use-max-or-ultra)

Pass the supported `model` and `reasoning_effort` explicitly when launching a worker. Use `fork_turns: "none"` and a self-contained `message` when the host requires fresh context for overrides or a clean brief is appropriate. A configured role can take precedence over a launch request. When the host offers inheritance or defaults only, delegate if the effective pair is known and suitable. Use another suitable supported pair from the cards or continue directly if a preference is unavailable. Surface an unavailable user-required pair and preserve that constraint. When reporting worker settings, use the settings confirmed by the host when available and label settings visible only in the request as requested. [Codex subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents)

In each card, **OpenAI** marks an adapted official example or starting point for that pair. **Delegate** marks a routing heuristic from this skill. The checks and escalation cues in every row are skill guidance.

## GPT-6 Luna

`gpt-6-luna` fits field extraction, classification, repetitive edits, and structured summaries when the worker can see what a correct result looks like. OpenAI gives `low` as an example for a narrow mechanical task and recommends `high` as a starting point when explicitly choosing Luna as a subagent. Work directly if the brief and readback would take longer than the task. [OpenAI model selection](https://learn.chatgpt.com/docs/model-selection), [Codex subagent reasoning effort](https://learn.chatgpt.com/docs/agent-configuration/subagents)

| Effort | When to choose it | How to verify and when to change course |
|---|---|---|
| `low` | **OpenAI** Extract specified fields or make repetitive edits with a known expected result. | Check record keys, completeness, and a sample of values against the originals. Return ambiguous rows separately. |
| `medium` | **Delegate** Normalize records from two known formats into one schema according to supplied rules. | Check one example of each format and a row with a missing value. Clarify the rule if a third format appears. |
| `high` | **OpenAI** Start here for a bounded assignment the worker can carry out independently. For example, find supporting evidence in several supplied documents. | Open the passages that determine the result. If sources materially conflict, give Sol the passages and the disputed question. |
| `xhigh` | **OpenAI** Gather updates from several accessible sources and prioritize them using explicit constraints. | Check the top results and a borderline inclusion or ranking. If the priorities themselves need to be decided, the coordinator makes that decision. |
| `max` | **Delegate** Untangle an unusual combination of exceptions within a small, self-contained rule set. | Check a case where two rules give different answers. If the rules themselves need to be reinterpreted, assign that question to Sol or Astra. |

## GPT-6.1 Terra

`gpt-6.1-terra` fits work that depends on reading a label or chart, comparing screens, or inspecting an app's state. It also suits clear writing grounded in visual evidence. Acting in an app requires the corresponding tool and authorization. Obtain a clearer image when the evidence is unreadable. [OpenAI model selection](https://learn.chatgpt.com/docs/model-selection), [Terra model capabilities in the API](https://developers.openai.com/api/docs/models/gpt-6.1-terra)

| Effort | When to choose it | How to verify and when to change course |
|---|---|---|
| `low` | **Delegate** Read a label, value, or clearly visible state on one screen. | Check the exact location in the image. If a label is unreadable, get the original or a larger image. |
| `medium` | **OpenAI** Follow a clear sequence in an app, update an authorized record, or make a narrow change with a concrete check. | Open the resulting state and compare it with the expected state. Explain any unexpected transition before continuing. |
| `high` | **Delegate** Compare several screens or charts where filters, scales, or units change what the values mean. | Trace a differing value back to its label and filter. Obtain the underlying data for an exact recalculation. |
| `xhigh` | **Delegate** Diagnose a UI failure by testing hypotheses about the sequence of transitions. | Reproduce the transition that determines the answer. If application logic is responsible, give Sol the sequence and observations. |
| `max` | **Delegate** Interpret a complex diagram whose conclusion depends on several related visual markings. | Trace the critical relationship on the original diagram and check the legend. Request any missing portion needed to verify it. |
| `ultra` | **Delegate** Coordinate a visual audit that can be split across independent screens or surfaces available in parallel. | Verify the evidence for each surface. If the audit involves edits to one shared screen, assign that screen to one worker. |

## GPT-6.2 Sol

`gpt-6.2-sol` fits day-to-day coordination, coding, documents, and research across sources. Use it to turn evidence into a tested fix, a reconciled report, or a sourced decision. If the coordinator is already using Sol and has the necessary context, compare direct work with the time required to brief another worker. [OpenAI model selection](https://learn.chatgpt.com/docs/model-selection)

| Effort | When to choose it | How to verify and when to change course |
|---|---|---|
| `low` | **Delegate** Make a mechanical edit in a known location with a clear effect. | Inspect the change or verify the specific output. If the cause of a defect is unclear, diagnose it first. |
| `medium` | **OpenAI** Fix a bug, add a bounded feature, or draft a document for review. | Check the normal entry point or verify the decisive statements against sources. Flag contradictions for investigation. |
| `high` | **Delegate** Investigate several plausible causes of an error or discrepancy among sources. | Find a check that distinguishes the explanations. Revise the hypothesis if that check disproves the original premise. |
| `xhigh` | **OpenAI** Carry out multistep work in which test results determine what to do next. | Run the entire affected scenario. If an architectural choice emerges with substantial rework at stake, resolve it separately. |
| `max` | **Delegate** Investigate one complex implementation dependency when the cause of a failure determines whether the whole fix is correct. | Derive a testable consequence from the hypothesis and check it. Bring in Astra for the specific decision if the work calls for choosing between architectures. |
| `ultra` | **Delegate** Coordinate the whole task while Luna or Terra handles independent work that can run alongside the coordinator's work. | Verify and integrate the results. If only one short edit remains, do it directly. |

## GPT-6.2 Astra

`gpt-6.2-astra` fits coordination of especially complex architecture and consequential assignments in a Sol-led task. Start here when a poor decision would force changes across several components, when an error would be hard to detect, or when checking a weak result would approach the cost of doing the work again. A clear brief can warrant `low` even for consequential work. Choose effort based on what remains uncertain. [OpenAI model selection](https://learn.chatgpt.com/docs/model-selection)

| Effort | When to choose it | How to verify and when to change course |
|---|---|---|
| `low` | **OpenAI** Turn a clear, complete brief into a polished deliverable ready for its audience. | Check the requirements and suitability for the intended audience. Resolve any contradiction in the brief separately. |
| `medium` | **OpenAI** Plan and carry out a complex project, updating the plan as facts emerge. | Check the dependencies and the next decision against the actual constraint. Surface a hidden assumption if it changes the plan. |
| `high` | **Delegate** Independently review a specific costly decision, such as schema compatibility during a migration. | Test the assumption that controls the choice. If it fails, consider an alternative before dependent work begins. |
| `xhigh` | **OpenAI** Compare architecture options, test competing hypotheses, and weigh the trade-offs. | State and test the condition that would change the recommendation. Obtain the source first if required data is missing. |
| `max` | **Delegate** Examine one tightly coupled chain of reasoning with costly consequences, such as write durability across multiple failures. | Test an edge case or construct a counterexample. Record the remaining uncertainty if practical verification is limited. |
| `ultra` | **Delegate** Coordinate an architecture project with independent questions about compatibility, implementation, and migration. | Test shared assumptions and check that the parts work together. The coordinator makes the final choice and evaluates the risk. |

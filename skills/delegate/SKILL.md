---
name: delegate
description: Execute a requested task directly or with native subagents, choosing the shortest path to a verified result and retaining ownership of integration.
license: MIT
metadata:
  version: "0.1.7"
---

# Delegate

Use `$delegate` for new work or to continue from accepted work, decisions, and sources. Keep the coordinator on the user's chosen model. Follow host and project rules and the user's language unless they request another. Respect deliverable language and quote sources in their original wording.

## Choose a path

Identify the result, requirements, deciding check, and dependencies. Minimize expected time to a verified result, including briefing, launch, waiting, integration, checks, and rework. Break close ties with fewer tokens. Do short or tightly coupled work directly without routing references, including quick single-command batches. Delegate bounded work if overlap, worker speed, or independent judgment outweighs cost. Resolve prerequisites before launch. Start ready workers before unrelated work when useful overlap is expected. Batch similar work, give shared outputs one writer, and respect capacity. If workers are unavailable, adjust the split or work directly.

## Brief and launch

Match the model to the work and the cost of error. Use Luna for routine work, Terra for visual work, Sol for code, documents, or synthesis, and Astra for difficult judgments. Give costly or hard-to-detect errors a capable executor from the start. Use low effort for a clear procedure, medium for connected steps, and high for competing explanations. For harder reasoning, uncertain settings, or a specific model trade-off, read the relevant part of [model routing](references/model-routing.md).

Check the active tool and set the supported model and reasoning effort explicitly when possible. Use fresh context when required or when inheritance would share more than the minimum authorized context. If a pair is unavailable, choose a suitable supported pair, use suitable known defaults, or work directly. Honor a user-required pair and report its unavailability rather than substituting.

Give workers the outcome, original requirements, read/write scope, deciding check, and reserved choices. Share only necessary authorized context, including inherited context. Workers choose reversible methods, verify their result, and correct routine issues. The coordinator owns material decisions, integration, and further delegation unless authorized otherwise. External or irreversible actions stay with the authorized actor. For a reserved decision, request facts, options, and consequences and hold dependent work. Consult [delegation boundaries](references/delegation.md) for Luna evidence work, inaccessible sources, disputed requirements, shared edits, blockers, or unclear repairs.

## Accept or repair

Advance independent work. Use completion notifications and ready results, and stop unnecessary work when supported. Intervene on blockers, material drift, or user changes. Check each result you will use against the deciding evidence. For a costly risk, use independent review when it materially helps. Give the reviewer the original evidence and criteria.

- **Accept** when requirements and checks pass and the parts agree.
- **Repair part** for a local defect. Specify the correction and recheck the changed and dependent results.
- **Redo the affected assignment** when the result is unreliable. Return to the original inputs, correct the brief, and take over or change executor. Preserve accepted work elsewhere. Resolve missing inputs or permissions before escalating effort.

Report the result, checks, and material limits. Keep required user acceptance separate. Summarize worker settings in one line, distinguishing confirmed, requested, and unknown.

After the task, record a [local usage receipt](references/usage-journal.md) only with explicit user or project opt-in to an authorized destination.

After verification, if this task showed the same instruction-level failure more than once and automatic preparation is authorized, follow the [maintenance handoff](references/improving-the-skill.md) for one short, prepare-only `$delegate-improve` run. Prefer the authorized separate chat when available. Return the result and dispatch status without waiting. Apply only the exact verified patch after explicit user approval.

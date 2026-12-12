# Local usage journal

Record the current Delegate task only with explicit user or project opt-in and an authorized destination. Use one shell invocation at completed delivery, after the deciding check. Use the acceptance state available at delivery and do not start an extra model turn to get an answer or fill measurements. Skip benchmark and improvement tasks unless the user explicitly requests a synthetic receipt for them.

In a checkout where `.local/` is ignored, the suggested destination is the absolute path to the `.local/delegate-usage/receipts` directory. Elsewhere, use a private local directory approved by the user. Python 3 and a local POSIX filesystem supporting hard links are required. Keep receipts out of the skill package, source control, shared folders, and synced storage. The writer creates missing directories privately and requires a destination owned by the current user with no group or other permission bits. Use a directory under trusted local ancestors, with no shared access through filesystem ACLs.

Pass one UTF-8 JSON object on standard input. This synthetic example uses the writer from the package that was actually used for the task.

```sh
python3 "/absolute/path/to/delegate/scripts/record_usage.py" \
  --directory "/absolute/path/to/.local/delegate-usage/receipts" <<'JSON'
{
  "task_kind": "documents",
  "route": "one_worker",
  "verification": "passed",
  "user_acceptance": "pending",
  "rework": "none",
  "issue": "none",
  "skill_version": {"value": "0.1.7", "source": "observed"},
  "workers": [{
    "model": {"value": "gpt-6.1-terra", "source": "host"},
    "effort": {"value": "high", "source": "requested"}
  }],
  "elapsed_ms": 8000,
  "first_dispatch_ms": 1500,
  "tokens": {"scope": "coordinator", "input": 400, "cached": null, "output": 180}
}
JSON
```

## Receipt fields

| Required field | Allowed values |
| --- | --- |
| `task_kind` | `code`, `documents`, `research`, `data`, `design`, `operations`, `other` |
| `route` | `direct`, `one_worker`, `parallel_workers`, `sequential_workers`. Record the route actually used. |
| `verification` | `passed`, `partial`, `failed`, `not_run`, `unknown` |
| `user_acceptance` | `accepted`, `rejected`, `pending`, `not_required`, `unknown`. Use `accepted` only with a user acceptance signal. |
| `rework` | `none`, `repair`, `redo`, `unknown`. Record the most substantial rework actually done. |
| `issue` | `none`, `routing`, `briefing`, `verification`, `coordination`, `host`, `missing_input`, `permission`, `transient`, `other`, `unknown`. Use a single category. |
| `skill_version` | `{"value": "0.1.7", "source": "observed"}` when directly observed in the source loaded for this task. Numeric major, minor, and patch components have at most three digits each. Otherwise use `{"value": null, "source": "unknown"}`. |

Optional fields may be omitted when unavailable.

- `coordinator` is a settings object. `workers` is a list of up to 32 such objects. Each object has `model` and `effort` fields. Their values are objects with `value` and `source`. Use `host` for settings confirmed by the host and `requested` for settings visible only in the request. For a choice absent from the allowlist or a setting without evidence, use `{"value": null, "source": "unknown"}`. Model values are `gpt-6-luna`, `gpt-6.1-terra`, `gpt-6.2-sol`, and `gpt-6.2-astra`. Effort values are `low`, `medium`, `high`, `xhigh`, `max`, and `ultra`. A direct route has no worker settings.
- `elapsed_ms` and `first_dispatch_ms` are measured milliseconds since task start, or `null`. First dispatch applies only when a worker was launched and must be within known elapsed time. Record measured values and leave unknown measurements null.
- `tokens` is an object with `scope`, `input`, `cached`, and `output` or `null`. Use `coordinator` for coordinator-only measures and `complete` when the measured totals cover the coordinator and all workers. Counts are integers or `null`. Cached tokens require a known input count and cannot exceed it. Omit the object or use `null` if the scope cannot be established. All numeric measurements range from 0 through 9,007,199,254,740,991.
- `receipt_id` is a random canonical lowercase UUID version 4. Omit it on first use to have the writer generate one. The writer prints only this ID on success. A caller that already has a locally generated random UUID for this receipt may supply it up front and keep it for retry. A retry uses the original object and the same ID. Identical content succeeds without replacing the file. Different content with the same ID fails. If the generated ID was never returned, reusing the ID requires that it be present in the caller's current task context.

The journal accepts the fields above and rejects additional or duplicate fields. Exclude chat, prompt, result, and source text, paths, links, account identifiers, and IDs derived from chat or run metadata. The destination path is a command argument. Receipt files contain only the typed input plus the generated ID when omitted. No global hook, history read, external transfer, scheduled review, or automatic package adoption is part of this workflow. Any potential package change goes through the separate maintenance workflow, with explicit approval of the exact verified patch.

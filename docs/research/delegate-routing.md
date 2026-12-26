# Does calling Delegate save time?

**Start in ordinary mode.** Delegate 0.1.1 finished sooner in **3 of 9 paired comparisons** on real materials. Only the code fix favored Delegate in both run orders. The 0.1.8 candidate has **zero matched real-world pairs**. Its speed advantage, if any, remains unknown.

## What we compared

Both modes could use tools and assign workers. Only one received an explicit `$delegate` invocation. Within each pair we held the inputs, access, coordinator model, reasoning effort and acceptance checks fixed. Paired times include client startup, work, waiting, any repairs and verification. We excluded incomplete trials and runs that prescribed a worker.

## 0.1.1 · Nine pairs on four tasks

All 18 first submissions passed. Checks covered facts and citations for the audit, documents and research, and regression tests plus independent cases for the code fix. The research task used frozen sources, so timing excludes finding them online.

Times are seconds. Subtract ordinary time from Delegate time to reproduce the last column. Negative values favor Delegate.

| Task | Coordinator | Ran first | Ordinary | Delegate | Difference |
|---|---|---|---:|---:|---:|
| Package audit | Astra 6.2 Ultra | Ordinary | 68.603 | 65.463 | −3.140 |
| Package audit | Astra 6.2 Ultra | Delegate | 65.719 | 76.272 | +10.553 |
| Documents | Astra 6.2 Ultra | Ordinary | 118.717 | 118.749 | +0.032 |
| Documents | Astra 6.2 Ultra | Delegate | 109.654 | 147.229 | +37.575 |
| Research | Astra 6.2 Ultra | Delegate | 85.202 | 132.763 | +47.561 |
| Research | Astra 6.2 Ultra | Ordinary | 80.658 | 82.115 | +1.457 |
| Code fix | Astra 6.2 Ultra | Ordinary | 191.474 | 184.706 | −6.768 |
| Code fix | Astra 6.2 Ultra | Delegate | 87.677 | 84.401 | −3.276 |
| Documents | Sol 6.2 Ultra | Ordinary | 100.641 | 150.432 | +49.791 |

Six runs took longer with Delegate, including a near tie of 32 milliseconds. On code, both modes used one worker. Each mode varied by over 100 seconds between code runs, much more than either gain. Worker choices, cache state and host load varied. Complete token counts across participants were unavailable.

## 0.1.7 · Pilot and separate synthetic comparison

In a ten-task pilot, nine results passed and one was partial. Two tasks needed repairs. Eight had timings. The median across the seven timed passes was **54.812 seconds**. All ten invoked Delegate, even when the coordinator worked alone. This pilot had no ordinary control.

A separate Astra 6.3 Ultra test used synthetic tasks with independent parts. Two of five pairs met the effort requirement. In the other three, workers ran below the requested effort. All four eligible runs passed on the first submission and used no workers.

| Task | Ordinary, s | Delegate, s | Ordinary tokens | Delegate tokens |
|---|---:|---:|---:|---:|
| Code fixes | 40.197 | 36.564 | 44,089 | 50,189 |
| Source reconciliation | 32.216 | 32.925 | 42,156 | 23,384 |

Startup changed the source result. After startup Delegate saved 4.853 seconds, but including startup it took 0.709 seconds longer. Across both pairs, Delegate used 14.7% fewer tokens including cached input. Excluding cached input, it used 16.4% more (18,149 versus 15,589). Neither count measures price.

## 0.1.8 candidate · Behavior checks only

Both final synthetic checks passed. Three independent commands overlapped for 435 milliseconds. In a separate case a worker supplied all four source locations on the first handoff. Two earlier attempts failed the first-handoff check despite correct final answers. Command overlap measures concurrency only. Without a matched control we cannot compare time, token use or quality on real work.

## When to try it

Consider Delegate when substantial tasks can run independently and their outputs are cheap to verify, or when an independent check could catch a costly mistake. Before adopting it for a recurring task, run both modes on identical inputs, reverse the order and require the same quality. Compare time through acceptance and count every participant once.

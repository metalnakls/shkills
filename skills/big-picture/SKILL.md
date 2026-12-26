---
name: big-picture
description: Investigate recurring regressions, repeated cache rebuilds, competing builds, or differences between tested and shipped behavior. Use when earlier fixes missed the same symptom or passing tests fail to catch it. Skip routine one-off edits.
---

# Big Picture

Find both the cause of the user-visible failure and the reason the development process let it recur. Make the next regression easy to detect. Keep the scope tied to the reported experience.

Pick the most informative check for the specific failure. The examples below are alternatives. Recheck a real failure after a fix. If progress stalls, stop and share the evidence and ask what to try next. Never turn a simple edit into an audit.

## Start with a concrete failure

- State what a user does, what they expect to see, when it must happen, and what must survive interruption or restart. Identify the actual build, configuration, workload and entry point.
- Read the project rules, system guide, relevant history, outstanding changes and existing checks. Trace earlier fixes through the current callers. Distinguish a missed path, a reverted fix, an untested timing window and an old installed build.
- For an audit, rank findings and give the smallest experiment that could disprove each. For an authorized fix, use the most informative experiment and implement the supported change. Preserve other work and existing behavior. A review alone grants no permission to change product behavior, install, publish or alter CI.

## Trace the decisions

Follow real input through state, persistence, platform adapters and visible output. Compare sibling routes side by side. Identify who writes each fact, which copy wins, what invalidates it and what happens when an old callback finishes late. Check both foreground and background owners when they interact.

Find the first place the routes disagree. Give the semantic decision one owner, pass explicit inputs from each caller and remove superseded logic within scope. Keep genuinely different platform mechanics separate. Split a controller when a specific responsibility can move behind a testable boundary. File length alone is weak evidence.

If successive fixes miss the same symptom, compare their predictions with what actually happened. Trace the first divergence from a known working case. Check whether another caller, state owner or lifecycle event undoes the fix. Pick a probe that distinguishes the competing explanations before changing more code.

## Concurrent work

- Before starting heavy work, check active builds and renders, CPU load, memory pressure and competing disk or GPU work. Reuse compatible work already in progress. Limit parallelism or defer your own heavy stage if needed. Keep benchmarks clear of unrelated contention unless contention is the workload. Leave other people’s jobs alone.
- Check who is writing to the checkout, build directory and release destination. Follow the project’s collaboration rules and leave unrelated or ambiguous changes alone. For a push or release, compare the exact approved commit, package digest and destination with what will go out. If the branch advanced, verify the outgoing range still contains only approved changes.

## Repeated cache rebuilds

Repeatedly rebuilding or downloading the same inputs signals ongoing use. Keep compatible caches across runs and tasks while work is active or paused, even if this task created them. Closing a resource should leave reusable data intact.

Compare cache paths, keys, toolchains and inputs across runs. Trace restore, save and cleanup steps. For accidental misses, reuse a stable project path and invalidate only affected entries. Run clean-build checks in isolation. Follow the project’s retention policy. Ask before removing anything whose ownership or reuse is uncertain.

## Find why the regression went undetected

- Reproduce on the old path, or record the precise missing evidence. Read the assertions and the commands that actually run. Check whether a green test bypasses the production caller, waits through the failure, mocks the disputed boundary or runs only by hand.
- Prefer one regression check at the closest real boundary. Check adjacent routes, reversals, cancellation, stale responses, cold starts or upgrades as relevant. Preserve a working control case.
- For durable state, check the last writer. Read the stored value after shutdown finishes, then verify the first result in a fresh process before retries or corrective actions. Include implicit saves by frameworks and libraries. Check whether a test profile or custom storage directory bypasses the normal recovery path.
- Treat teardown as part of the test. Verify a clean exit and one cleanup per resource when close, cancellation and quit overlap. Preserve the original failure if cleanup also fails.
- Match the user’s data size, timing and access path. Exercise both sides of the suspected limit and keep a normal case for comparison. Confirm the fixture can reproduce the original failure.
- Use existing timings first. Separate waiting, compilation, tests, packaging, signing and deployment. Account for overlap and compare cold and warm runs separately. Optimize the stage that delays completion, then repeat the same workload. Measure the user-visible result alongside elapsed time, CPU, slow frames and retained memory as relevant. Report variance and investigate contradictory runs. Confirm any improvement in the actual interaction before claiming it.
- Compare debug, optimized, installed and distributed artifacts where differences matter. Verify build identity, feature flags, dependencies, signing, migration and update ordering as applicable. Inspect the actual install and release commands. Confirm which checks can stop a bad build. Keep timing diagnostics separate from deterministic blockers unless a reliable budget exists.
- Prefer the smallest durable change. Keep a useful reproducer when recurrence warrants it. Delivery requires authorization. Avoid adding abstractions, checklists or jobs without evidence they prevent a failure.

## Partial failures

Locate the last confirmed success using logs, hashes and destination state. A timeout may follow a successful write. Check whether the action took effect before retrying. For a transient failure, reuse verified inputs and retry only the failed step within the existing authorization. Bound retries and stop if the error changes or a newer delivery supersedes this one. Recheck only the affected failure or required safety condition. If an input changed, resume at the first affected step.

## Examples of useful probes

- **Release** — If the signed download is correct but the feed points to an older version, inspect feed deployment. Reuse the verified archive and check the live feed after recovery.
- **Build cache** — Compare two equivalent builds using existing logs when possible. Verify the second skips unchanged work and a real input change still rebuilds the affected output. Record time or downloads saved when measurable.
- **Persistence** — Change a setting, quit, then reopen the app. Compare the value at shutdown with the value the first screen reads before background sync runs.
- **Stale results** — Submit two searches and let the older request finish last. Check which result the user sees and whether a late callback overwrites the newer result.

## Report

Lead with the user outcome. Explain the cause, why it escaped and which check would now catch it. Distinguish measured results, remaining risks and unverified environments. For follow-up work, rank by user impact, recurrence and confidence. Say when a local fix is sufficient.

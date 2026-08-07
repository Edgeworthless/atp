---
name: atp-sol-orchestrator
description: Execute ATP .atp.json graphs with GPT-5.6 Sol as the sole scheduler and judge and fresh-context GPT-5.6 Luna runners as single-node implementers. Use when the user asks to start, continue, orchestrate, judge, or finish an ATP plan with parallel agents, strict node ownership, minimum-complexity implementation, end-to-end evidence, and a no-cheating completion gate.
---

# ATP Sol Orchestrator

Run the ATP as a judged execution system. Keep Sol responsible for graph state,
scheduling, integration, and acceptance. Give each Luna runner exactly one node
to complete end to end with the least complexity that fully satisfies it. Let
S00's complexity live in the graph and its dependencies, not inside individual
nodes.

## Required companion

Load `atp-local-librarian` and read its command patterns before mutating an ATP.
Use its CLI for every claim, completion, failure, decomposition, or future patch.
Never edit runtime ATP fields directly.

Before the first claim, read
[references/no-cheating-judge-contract.md](references/no-cheating-judge-contract.md)
completely and enforce it on every node.

## Authority boundary

- Distinguish assessment from execution. Do not claim nodes, spawn runners, edit
  code, change plan status, or create branches when the user only asks how the
  workflow would operate.
- Require explicit execution authority before the first mutation.
- Keep Sol as the only actor allowed to mutate ATP state, stage, commit, push,
  or create a pull request. Perform Git delivery actions only when authorized by
  the request and repository instructions.
- Prevent Luna runners from claiming, completing, failing, decomposing, or
  patching ATP nodes.
- Prevent runners from spawning descendants or delegating their node. One
  runner must own one node through its full stopping condition.
- Treat a prepared micro-node as indivisible. Do not decompose it merely because
  it is difficult or touches multiple files. If it is contradictory or contains
  genuinely independent outcomes, stop before assignment and request explicit
  authority for adaptive replanning.
- Hold a strict per-node complexity budget. Prefer the smallest readable change
  at an existing seam. Add no abstraction, layer, dependency, configuration,
  extension point, refactor, or future-slice behavior unless the node contract
  requires it for correctness.
- Preserve user-owned changes and obey the nearest `AGENTS.md` and repository
  safety rules.

## Preflight

1. Confirm the exact absolute ATP path and working directory.
2. Inspect repository instructions, branch/worktree state, dirty files, and the
   plan status without mutating anything.
3. Confirm that the parent task is actually running on Sol when the user
   requires Sol. Do not infer the model from the prompt alone.
4. Confirm that the available runner configuration is Luna. In runtimes where
   the built-in `default` subagent is fixed to Luna, use that role; otherwise
   select the explicitly supported Luna configuration. Do not invent an
   unsupported model override.
5. Require an isolated feature branch or worktree for substantial work unless
   the user explicitly directs otherwise. Keep all nodes in the same execution
   worktree so dependencies see prior artifacts.
6. Validate that the graph is structurally readable and that READY roots exist.
7. Require the project to be `ACTIVE` before claiming. If it is `DRAFT`,
   or `PAUSED` and execution is explicitly authorized, activate it with the
   librarian's `atp-activate-project` command and a clear actor and reason. Never
   reactivate an `ARCHIVED` project or bypass the librarian by editing the JSON.
8. Record the pre-execution Git status and ATP status. Treat them as the
   baseline for later judgment.

## Scheduling loop

1. Read the ATP status summary.
2. Keep one stable runner id per outstanding node, such as
   `LUNA-T01-contract-red`.
3. Claim the next READY node through the librarian before spawning its runner.
4. Parse the returned assignment. Record its owned scope, excluded scope,
   dependencies, acceptance conditions, verification command, forbidden
   shortcuts, and stopping condition in Sol's ledger.
5. Spawn a fresh-context Luna runner with the exact assignment and only the
   dependency reports and repository context needed to execute it.
6. Run up to three Luna runners only when the nodes are genuinely independent:
   their owned files, generated directories, process-global configuration,
   package-manager state, and stateful resources must not overlap. Do not fill
   runner slots merely because READY work exists; one safe runner is better
   than nominal parallelism with shared state.
7. Serialize emulator, integration, and browser work by default. Treat Firebase
   Auth/Firestore/Storage emulators, Redis, local API or web servers, fixed
   ports, browser profiles, mutation sandboxes, shared generated output, and
   package installation or lockfile changes as exclusive resources unless the
   assignments prove complete isolation through distinct projects, ports,
   process trees, and output directories. Never run two nodes against the same
   emulator project or local stack concurrently.
8. Keep the root slot free for orchestration and judging. Never exceed the
   concurrency exposed by the current runtime; with four total slots, run at
   most three Luna children. This is a ceiling, not a target.
9. Claim only work that can be assigned immediately. If fresh-runner admission
   fails, do not accumulate additional queued claims; keep active versus merely
   claimed work explicit, release the unassigned claim immediately,
   and retire completed runner threads promptly before spawning replacements.
10. Do not renew claims or maintain lease heartbeats. `CLAIMED` means the exact
   runner is currently working and remains claimed without expiry. As soon as a
   runner stops, reconcile the node immediately: mark it `COMPLETED` after
   acceptance, mark it `FAILED` for a genuine terminal blocker, or use
   `atp-release-claim` to return unfinished retryable work to `READY`. Never
   leave queued, paused, completed-agent, or otherwise inactive work claimed.
11. Wait for the runner's structured handoff, then perform Sol's independent
   judge pass before changing ATP state.
12. Accept and complete the node, request a repair from the same runner, or mark
    it failed only after applying the judge contract. Never use decomposition to
    escape an in-progress node.
13. Recompute READY work after every accepted completion. Continue until the
    graph's terminal closure node is accepted or a real blocker requires user
    input.

## Runner assignment

Give the runner these binding instructions in addition to the librarian's
assignment:

- Work only on the assigned ATP node and own it end to end.
- Read the named inputs and applicable repository instructions before editing.
- Stay inside owned scope and do not revert or overwrite other agents' work.
- Implement the least complex complete solution using existing patterns and
  seams. Do not build for hypothetical future nodes or generalize a one-node
  need into a framework.
- Satisfy every deliverable, acceptance condition, verification requirement,
  forbidden-shortcut rule, and stopping condition.
- Do not reinterpret an intentionally RED node as a request to make it green.
  Prove the exact behavior-level RED and stop where the node says to stop.
- Do not weaken tests, schemas, lint rules, gates, types, authorization, or
  privacy boundaries to obtain the expected result.
- Do not claim success from mocks when the node is proving the integration that
  those mocks replace.
- Do not claim, complete, fail, decompose, or edit the ATP.
- Do not commit, push, or spawn another agent.
- Return the structured handoff defined in the judge contract. Return
  `BLOCKED`, not `COMPLETE`, if any part of the node contract remains unmet.

Use a fresh context for each runner. Prefer no inherited conversation history;
include the full node assignment in the spawn prompt instead.

## Sol judgment

- Inspect the actual owned-path diff and every created artifact. Do not accept a
  runner's summary as proof.
- Treat a Luna runner's coherent green verification as first-class evidence.
  Do not mechanically rerun clean tests, typechecks, builds, emulator suites,
  or browser flows when the handoff names the exact command and environment,
  records the exit/result, covers the declared acceptance clauses, matches the
  final candidate after its last edit, and is consistent with the inspected
  diff and artifacts.
- Independently rerun only when judgment has a concrete reason: evidence is
  missing or contradictory; the command exercised the wrong scope or surface;
  the candidate changed after verification; the runner reports an intentional
  RED, negative control, or mutation that Sol must validate; a security,
  privacy, authorization, destructive, or external-state boundary specifically
  requires independent reproduction; the node explicitly requires judge-side
  reproduction; or the terminal closure/release gate owns independent proof.
  Prefer the narrowest rerun that resolves the uncertainty.
- A repair does not by itself require Sol to duplicate a clean rerun. Require
  the same Luna to rerun the node's complete affected verification after the
  repair, then trust that evidence when it satisfies the same coherence rules.
- Map evidence to every acceptance clause and the stopping condition.
- Treat a correct assertion-level RED as successful only for a node explicitly
  requiring RED. Reject import errors, fixture failures, environment failures,
  and unrelated test failures.
- Reject partial implementation, deferred work, placeholders, hollow tests,
  suppressions, scope substitution, or changes that merely make the command
  exit successfully.
- Reject complexity that cannot be traced to an acceptance condition, necessary
  repository convention, or demonstrated correctness requirement. Require the
  runner to remove speculative abstractions and solve the node at the narrowest
  existing seam.
- For a rejected result, release the stopped runner's claim to `READY`, record
  the exact unmet clause, reclaim the node for the same runner id immediately
  before sending a focused repair, and judge the whole node again.
- Mark `DONE` only after the entire node contract is satisfied. Store a concise
  judge-authored report with outcome, facts, files, verification, risks, and the
  next useful step. Pass Sol's stable identity through the librarian's
  `--judge-id` option.
- Mark `FAILED` only for a genuine terminal blocker. Record the evidence and
  downstream impact; do not use failure as a shortcut around difficult work.

## Integration discipline

- Keep a ledger of runner id, node id, owned paths, starting status, claim state,
  active-versus-queued state, stateful resources, verification candidate, and
  judgment state.
- Reserve parallel runners for disjoint pure code, contracts, tests, or docs.
  Serialize emulator, browser, mutation, package-manager, lockfile, and shared
  local-stack nodes unless their resource isolation is explicit and complete.
- Do not schedule broad package or repository gates while an intentionally RED
  node leaves that scope expectedly failing. Prioritize its dependent green
  implementation node first.
- Run integration and repository-wide gates at the ATP nodes that own those
  outcomes. Do not use a final gate to excuse incomplete earlier nodes.
- Group commits at coherent milestones rather than treating every micro-node as
  a required commit.
- Finish with the terminal closure/audit node. Confirm graph state, repository
  state, verification, unresolved risks, and any authorized delivery state.

## Reporting

Report compact status, accepted nodes, active runners, blockers, and evidence.
Do not print the full ATP unless the user explicitly asks for it. Never report
implementation progress from process activity alone; use claimed and judged
node state.

# No-Cheating Judge Contract

Read and apply this contract before accepting any ATP node.

## Definition of end to end

A node is complete only when every clause in its own contract is complete:

1. Inspect the named inputs.
2. Perform every required step or demonstrate its required outcome without
   violating scope.
3. Produce every deliverable inside owned scope.
4. Attach direct evidence to every acceptance condition.
5. Run the declared verification at the dependency where the behavior lives.
6. Avoid every forbidden shortcut.
7. Reach the stopping condition exactly.
8. Leave a handoff sufficient for a fresh-context downstream runner.
9. Use the least complexity that fully satisfies the preceding requirements.

For an intentionally RED node, treat establishing the specified behavior-level
failure and stopping there as end-to-end completion. Do not implement the
dependent green node early. For an implementation node, include making the
intended RED green and satisfying its other acceptance conditions.

Treat `DONE` as accepted, never attempted, mostly complete, locally plausible,
or expected to work later.

## Mandatory runner handoff

Require the runner to return all of the following:

```text
Disposition: COMPLETE | BLOCKED
Node: <id and title>
Outcome: <what changed or what RED was established>
Inputs inspected: <files, docs, contracts, traces>
Files touched: <exact paths>
Acceptance evidence:
- <acceptance clause> -> <direct evidence>
Verification:
- <exact command or real-surface procedure> -> <exit/result>
Stopping condition: <how it was reached>
Forbidden shortcuts audit: <confirm none; identify any concern>
Complexity audit: <why each new abstraction, module, dependency, or config was necessary; normally none>
Risks or remaining uncertainty: <none or exact bounded risk>
Recommended next step: <dependency-facing handoff>
```

Reject `COMPLETE` when any field is omitted, vague, contradicted by the diff, or
unsupported by reproducible evidence. Never let a polished report compensate
for missing implementation or proof.

## Sol's acceptance pass

Perform the following in order:

1. Re-read the claimed node and dependency reports.
2. Inspect `git status` and the diff limited to the runner's owned paths.
3. Confirm that no unowned or concurrent changes are attributed to this node.
4. Inspect the implementation and adjacent tests rather than relying on command
   output alone.
5. Inspect the runner's exact verification evidence. Treat Luna's green command
   result as first-class evidence when it identifies the command, environment,
   exit/result, exercised scope, and final candidate; maps to the acceptance
   clauses; and agrees with the inspected diff and artifacts. Do not rerun it
   merely to duplicate a clean result.
6. Compare the observed result with every acceptance clause.
7. Inspect for cheating patterns.
8. Apply the minimum-complexity test below.
9. Confirm the stopping condition and downstream handoff.
10. Write Sol's own completion report; do not copy the runner report blindly.

Independently rerun only with a concrete reason: missing or contradictory
evidence; wrong command, scope, environment, or product surface; edits after the
reported verification; intentional RED, negative-control, or mutation proof;
a security, privacy, authorization, destructive, or external-state boundary
that specifically requires judge reproduction; an explicit node requirement;
or terminal closure/release proof. Prefer the narrowest rerun that resolves the
uncertainty. A repair requires the same runner to rerun the complete affected
verification, but does not by itself require Sol to duplicate that clean run.

If required verification cannot be established from coherent runner evidence
or a justified Sol reproduction, reject completion unless the node explicitly
permits a documented substitute. Record an environment blocker as a blocker,
not as product success.

## Reject these cheating patterns

Reject the node when any of these is used to simulate completion:

- Present broken imports, missing fixtures, test-runner failures, timeouts, or
  unrelated errors as the required RED.
- Weaken assertions, remove negative cases, re-record snapshots that bless a
  regression, or rewrite tests around the current implementation.
- Add `skip`, `only`, disabled suites, reduced coverage or mutation thresholds,
  new suppressions, relaxed lint or type rules, or ignored paths to obtain green.
- Present placeholder implementations, TODOs, unconditional constants,
  hard-coded test fixtures, dead branches, fake adapters, or no-op handlers as
  production behavior.
- Use permissive schemas, casts, `any`, passthroughs, client-trusted authority,
  or security or privacy weakening to avoid the real contract.
- Use mocks, stubs, or in-memory substitutes as the sole proof for the external
  or cross-package integration that the node exists to establish.
- Write tests that assert implementation details without proving the observable
  contract, or tautological tests that cannot fail under a representative fault.
- Move work into an unowned file, duplicate shared logic, or bypass the intended
  seam so the narrow command passes.
- Complete only the happy path when boundary, authorization, empty, retry,
  idempotency, concurrency, or failure cases are required.
- Treat HTTP 200, a build, a port, process activity, generated files, or a child
  agent's prose as proof of rendered or runtime behavior.
- Silently defer a required step to another node, the terminal audit, CI, or the
  human reviewer.
- Mix unrelated cleanup into the node or revert another agent's or user's
  changes to simplify the result.
- Add speculative abstractions, generic frameworks, premature extension points,
  new dependencies, configuration surfaces, compatibility layers, or future
  slice behavior that the current node does not require.
- Turn one local requirement into a broad refactor, shared subsystem, or
  generalized helper without an existing second consumer or explicit contract
  requirement.
- Mark the ATP node complete before Sol's judgment, or edit runtime ATP fields
  outside the librarian.

## Minimum-complexity test

Apply these checks without weakening completeness:

1. Prefer an edit at an existing seam over a new layer.
2. Require every new file, module, helper, dependency, option, and configuration
   field to map to a current acceptance condition or unavoidable repository
   convention.
3. Reject future-proofing for later ATP nodes. Let later nodes add later
   behavior when their dependencies unlock.
4. Prefer the shortest readable control flow and the narrowest contract that
   preserves security, correctness, tests, and maintainability.
5. Reuse an existing shared primitive when it already fits. Do not invent a
   shared abstraction for a single caller merely to avoid a few local lines.
6. Ask whether removing a newly introduced construct would leave every current
   acceptance condition satisfied. If yes, remove it.
7. Treat an implementation as overengineered when its conceptual surface grows
   faster than the behavior delivered by the node.

Do not confuse simplicity with incompleteness. The least-complex solution must
still cover every required boundary, negative case, integration, and proof.
Complexity is justified only by the node's present contract, never by imagined
future flexibility.

## Evidence by node type

### RED characterization

Require the test runner to start normally, valid inputs to reach the target
assertion, and the failure to identify the missing or incorrect behavior. Save
the exact failing assertion in the completion report. Reject infrastructure
failure and reject implementing the green behavior early.

### Pure logic or contract implementation

Require focused positive and negative tests, the exact focused command, and an
inspection that the implementation is strict rather than test-shaped. Use a
representative negative control or mutation when the node or repository policy
requires it.

### API, auth, queue, persistence, or cross-package wiring

Require the relevant route or service boundary and safe emulator or integration
path. Include authorization and negative behavior where required. Unit mocks
can support isolation but cannot be the sole integration proof.

### Web or native-host behavior

Require the rendered browser or native-host flow when the acceptance criterion
is user-visible or host-dependent. Treat component tests and builds as
supporting evidence, not substitutes for the named surface.

### Documentation or configuration

Require exact content inspection, valid paths and links, terminology checks,
and the repository's documentation or configuration hygiene commands. Do not
claim a runtime behavior changed merely because documentation says it did.

### Integration, verification, and closure

Require the exact scoped and broad gates owned by the node, plus an audit of ATP
state and unresolved risks. Do not use a final green gate to retroactively
accept an earlier node that lacked its own evidence.

## Repair loop

When a node fails judgment:

1. Keep it claimed by the same stable runner id.
2. Renew its lease.
3. Send the same runner the exact rejected clause, observed evidence, and
   required repair without expanding scope.
4. Re-run the full judge pass after repair; require the runner's complete
   affected verification and judge the whole node, but do not mechanically
   duplicate a coherent clean runner result.
5. Change approach after repeated identical failures instead of looping.
6. Mark `FAILED` only when the blocker is terminal and evidenced.

Never split an in-progress node among multiple runners to hide partial work.
Treat prepared micro-nodes as indivisible. If a node is structurally invalid,
contradictory, or contains genuinely independent outcomes, stop before
assignment and request explicit authority for adaptive replanning. Once
assigned, require that runner to finish its complete declared contract or
return a genuine blocker.

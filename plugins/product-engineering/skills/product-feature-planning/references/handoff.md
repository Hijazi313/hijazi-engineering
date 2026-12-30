# Acceptance and handoff

**Load when** producing a non-trivial plan, acceptance criteria, readiness
assessment or implementation specification. Skip quick recommendations and
early exploration unless the user asks for these deliverables.

State the phase boundary, explicit exclusions, dependencies and observable
success condition. Compare viable approaches on setup, recurring work,
operational control, cost and reversibility where they affect the choice.
Do not introduce abstractions solely for hypothetical future needs.

Turn the main journey and highest-risk exceptions into observable checks.
Give the initial conditions, action and result. Use concrete boundary values.
For an agreed cap of 100 with 70 refunded, assuming eligible requests succeed:

- A confirmed refund of 30 leaves zero available.
- A request for 40 is rejected before contacting the provider.
- Two simultaneous requests for 20 produce at most one successful refund.

Check that criteria agree with scope, permissions, failure behavior and system
effects. Mark unresolved outcomes instead of inventing results.

Separate blockers from reversible assumptions and deferred details. State which
work can proceed, what each blocker prevents and a short implementation order.
Do not declare readiness with unresolved consequential behavior. For a full
handoff include relevant contracts, rollout and verification in the artifact.

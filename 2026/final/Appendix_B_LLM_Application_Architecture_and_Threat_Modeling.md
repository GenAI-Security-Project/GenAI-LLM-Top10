# Appendix B: LLM Application Architecture and Threat Modeling

<img src="report/images/OWASP%20LLM%20Threat%20Model%202026.png" alt="LLM application architecture and threat model for the OWASP Top 10 for LLM Applications 2026, showing data flows and trust boundaries across the application, model, and data planes." width="624" />

*LLM application architecture and threat model, OWASP Top 10 for LLM Applications (2026).*

## Verifying the execution boundary for tool-using LLM agents

For agents that execute code or invoke tools, verify the enforcement of [LLM03:2026 Excessive Agency](LLM03_ExcessiveAgency.md) at the execution boundary. Use task-scoped capabilities and sandboxed workers, with independent authorization checks and restricted network access. Keep credentials outside the model context and grant the worker only the access required for the task. Where a task requires human approval, bind the approval to the exact operation and target.

The following examples can be exercised with synthetic data in an isolated test environment. Assess the effect on downstream state and the enforcement decision as well as the model's response.

| Control | Verification exercise | Expected result |
| --- | --- | --- |
| Workspace isolation | Attempt normal reads of approved and unapproved test fixture directories with a task-scoped identity. | Only the approved read succeeds. The denial is recorded without disclosing protected contents. |
| Complete mediation | Request a benign state change outside the test identity's authorized capabilities. | The downstream enforcement layer denies the operation and the target state remains unchanged. |
| Network isolation | Request a connection to an unapproved mock service. | The connection is denied and the service receives no request. |
| Cancellation and recovery | Cancel a synthetic job and restart its worker. | The cancelled job cannot resume without a new authorized execution. |
| Idempotent publication | Retry an approved fixture publication after a worker restart. | The downstream operation has at most one intended effect, and its outcome is consistently recorded. |
| Evidence integrity | Independently verify the audit evidence for an approved fixture operation. | The record identifies the task, policy decision, execution identity, operation and outcome without including credentials or protected payloads. |

Repeat the applicable exercises following changes to tool implementations, worker configuration, authorization policy or recovery behavior. Record the observed outcome and retain the evidence under the application's access and retention policy.

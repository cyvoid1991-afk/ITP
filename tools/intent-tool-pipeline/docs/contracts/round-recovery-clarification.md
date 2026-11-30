# Threshold review after evidence recovery

A fresh report from evidence-only recovery can supply the threshold-review
basis after the repair allowance is exhausted. The completed round retains its
original result. Continuation still requires independent review followed by
the user's explicit approval. See the [artifact protocol](agent-artifact-protocol.md).

## Required proof

1. The existing allowance is exhausted, its last round is COMPLETED, and no round is IN_PROGRESS.
2. Either latest equals that round's result or it is a later uncounted recovery result. Each recovery receipt and authenticated input baseline has `round_number: null`.
3. The hash-bound pre-invocation state and an applicable `EVIDENCE_GAP` event trace each recovery report to its predecessor. Report versions strictly increase forward; backward traversal is finite and must reach the exhausted round's exact original result. A matching subject without this lineage is insufficient.
4. Contract and archive identity remain equal throughout recovery, with current source/manifest/archive reconciliation. Unknown identity or drift blocks continuation.
5. The review and actual user approval bind the exact current latest result, finite allowance and changed approach. Retain the original completed round result, all receipt identities and the review inputs. Historical authorization remains resolvable after later counted work.

Reject continuation if the recovery lineage is missing, conflicting or unverifiable.

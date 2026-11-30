# Compact pipeline guidance revision

Baseline: ITP `5a93c31`. The Root skill contains 4,467 whitespace-delimited words
and requires the 4,485-word command map before the first state change. A retained
control 1.2 run returned 16 procedure bodies for each specialist. The Contractor
and Verifier JSON evidence files were 663,776 and 660,593 bytes respectively.

## Implementation and acceptance

1. Give Root a stage index and a short normal path. Keep observable acceptance,
   RED/GREEN, delegation, independent verification and release decisions explicit.
   Link to specific sections for commands, revisions, repair and recovery at the
   point of use. Aim for 1,000–1,500 words in the entry skill.
2. Add a role view to the authenticated assignment loader and use it for new
   dispatch instructions. Return original role instructions, applicable procedures,
   task inputs and write boundaries. Keep the default full response and audit
   evidence. Test role selection, threshold review, integrity failures, and
   equivalence of assignment identity and allowed outputs across views.
3. Measure entry reading and the serialized responses using the same counting
   method before and after. Run the complete framework suite. Repeat a prepared
   engineering request in a fresh directory with separate Contractor and Verifier
   agents using the role view. Exercise a defective candidate, release blocking,
   one repair and re-verification. Keep external product files and run evidence
   outside the framework distribution. Record measured outcomes in the changelogs.

## Outcome

All three steps completed. Root reads 1,594 words across the entry skill and
default intake sections, down from 8,952 in those two documents. The Contractor
and Verifier role responses were 34,937 and 35,875 bytes. The previous full
responses exceeded 660,000 bytes. Both independent exercises reached release,
including a refused negative control and a passing re-verification. The suite
passed 723 tests with seven Windows-specific skips. See the
[component changelog](../../CHANGELOG.md) for the comparison method and
admission issues found during live validation.

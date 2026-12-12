# ITP public seed history

## 2026-12-12 - Restore Claude Code migration files in both framework archives

The December 2 guide links pointed outside the package inventory. Both the
ITP and public profiles now include the guide, Claude Code instructions,
seven skill entries and the static migration check. The guide distinguishes
framework archives from migration ZIPs that carry Git history. Existing
archives, source manifests and release identities remain unchanged.

The Framework distribution workflow checks both profiles on pull requests
and pushes to `main`. The local regression suite passed 728 tests and skipped
seven Windows-only cases on Linux. Both extracted archives passed the static
migration check. Hosted CI and native Claude Code invocation were not run.

## 2026-12-12 - Update Codex role presets to GPT-6.3 Astra

Intent Shaping and Contractor use `gpt-6.3-astra` at high effort. Verifier
uses the same model at medium effort. The registered roles and their fallback
presets agree so that executor availability does not change these settings.
For ordinary subagents, workers and explorers, Root can choose Astra 6.3 at
medium or high effort or keep the project default of Sol 6.2 at high effort.
Claude Code settings and existing release archives are unchanged.

All 56 delegation, role procedure, dispatch and rollout tests passed. The
host lists both Astra effort levels. Live agent dispatch was not tested.
Two distribution tests initially failed on both the model changes and base
commit `6a9fb2f`. The packaging revision above resolves the missing guide.

## 2026-12-06 - Delegate ordinary subagent model selection to Root

General subagents, workers and explorers each have a list of allowed model
and effort pairs. Root chooses per assignment. The Codex lists offer Sol/high
and Astra/medium or high. Claude Code starts with Sonnet/high. Checked the
role presets, delegation instructions and migration entry points.
The December 6 Claude Code migration ZIP replaces the December 3 and 4 ZIPs
and their checksums in deliverables. The guide is included in the checkout.

## 2026-12-04 - Read Contractor and Verifier settings from a repository preset

Root reads each role's model and effort from role-presets.json before assignment.
Codex and Claude Code have separate entries and share the same file format.
Generic Codex spawns explicitly pass both settings and request a fresh context.
Checked preset structure, package inclusion and role selection guidance.

The refreshed Claude Code migration ZIP includes the editable preset and guide.
Verified its SHA-256 checksum and all seven skill entries in a fresh extraction.

## 2026-12-03 - Package the working tree for local Claude Code

Moved the migration guide to docs/ and documented skill invocation and local
role model and effort selection. Checked the extracted files and ran the static
migration check. Native Claude settings and dispatch require the local client.

## 2026-12-03 - Shorten the repository delegation policy

Removed the custom-role inventory, historical notes and worked examples.
Root's worker assignment and integration rules remain in the policy. The
policy links to the maintained role submission and recovery procedures.
Checked the policy links and ran the delegation policy tests.

## 2026-12-03 - Explain ITP's purpose in the repository README

The introduction describes when to use ITP and how its three roles connect a
request to a verified package. Checked the description against the intent
review and build procedures. This revision changes documentation only.

## 2026-12-03 - Remove the problem-framing skill and two standalone roles

Removed the Codex and Claude Code entries for `problem-framing` and the Codex
registrations for `product_intake_consultant` and `theoretical_analysis_agent`.
Updated both package inventories and the delegation checks. The collaborative
intent shaping role remains available for standalone framing.

## 2026-12-03 - Clarify how to record revisions

The root instructions now identify where to record each revision and what an
entry should cover. The existing root and component changelogs retain their
formats. Verified both linked changelog paths and checked the diff for whitespace errors.

## 2026-12-02 - Revise intent review before build intake

Root now reviews six aspects of a tool request and reports whether contract
authoring can begin. The Codex and Claude Code entry points share the review
procedure. Existing build intake and contract gates remain compatible. The
static Claude migration check passed. Native Claude invocation is unverified.

## 2026-12-02 - ITP-20261202-CLAUDE-ROUTING - Add local Claude Code skill entry points

Claude Code loads the root rules and opens the canonical ITP skills through
project skill entry points. This setup reads role instructions directly.
The Python standard-library check verifies conversion, and a single
read-only Claude Code prompt checks invocation and routing on first use.
The conversion check passed on Linux. Missing router files and unexpected
Claude custom-agent registration were detected in isolated checks. Native
Claude Code dispatch remains unverified.
[Migration guide](docs/claude-migration.md)

## 2026-11-30 - ITP-20261130-COMPACT-GUIDANCE - Read procedures by stage and role

Root starts with a 1,224-word stage guide. A new-product intake uses four
command reference sections totaling 370 words. The previous entry guide and
command map together contained 8,952 words. The compact assignment view gives
specialists their original role instructions and task procedures. Existing
automation can still request the full audit response or omit the view option.
[Component history](tools/intent-tool-pipeline/CHANGELOG.md)

## 2026-11-30 - ITP-20261130-CURRENT-PIPELINE - Start every delivery at contract

Direct requests and prepared intent now use the same five-directory run layout.
The Contractor specifies acceptance checks, implementation supplies the tests,
and a separate Verifier judges the candidate. The registered Contractor uses
`gpt-6.2-astra` at high effort. Root chooses the model for a general-purpose
executor. The skills, CLI, templates and both distribution profiles describe
the current process. Use `4371cc1` to inspect a run created with the previous
layout. [Component history](tools/intent-tool-pipeline/CHANGELOG.md)

The maintained suite passed 717 tests and skipped seven. A live prepared request
exercised release blocking, one repair, independent re-verification and release.

## 2026-11-30 - ITP-20261130-WORKFLOW-B - Consolidate governed delivery on Workflow B

New deliveries start at the contract, including those with a prepared handoff.
The Contractor defines acceptance checks before implementation. A separate
Verifier evaluates the tests and the candidate. Registered and general-purpose
executors receive the same role instructions. Historical Workflow A records
remain readable, and B can continue from a completed, registered frame.

The final refactor reuses the authenticated procedure binding when reading
historical submissions and uses the same rule to select the product files
at assignment and revalidation. Both receipts from the earlier cloud run
replayed byte for byte. The full suite at `532d1d9` had 737 passes, seven skips
and the same three packaging failures observed on the base `5a2dad7`.
[Pull request #3](https://github.com/cyvoid1991-afk/ITP/pull/3) · [Component history](tools/intent-tool-pipeline/CHANGELOG.md)

## 2026-11-29 - ITP-20261129-SHARED-ROLE-INSTRUCTIONS - Share role instructions across executors

Contractors and Verifiers now read the same role-specific instructions whether
the host starts a registered role or a general-purpose agent. Each skill owns
its role document. Control 1.2 includes its text and digest in the assignment.
[Pipeline history](tools/intent-tool-pipeline/CHANGELOG.md)

## 2026-11-29 - ITP-20261129-B-ONLY - Retire Workflow A and move test design into the contract

Workflow B is the sole governed workflow for new deliveries. Direct requests
and prepared handoffs both start at the contract. The Contractor specifies
how to test each requirement, the implementation team writes the tests, and
a separate Verifier checks the delivered assertions and candidate. Historical
A records remain available for validation. Runs with a completed, registered
frame can continue in B. The component history includes compatibility checks
and the results of a live prepared-handoff run. [Pipeline history](tools/intent-tool-pipeline/CHANGELOG.md)

## 2026-11-29 - ITP-20261129-B-DISPATCH - Run Workflow B on general-purpose agent hosts

Root can now assign the Contractor and independent Verifier to separate
host-identified agents on a new, opted-in control 1.2 run. Root records who
implements, integrates and repairs the candidate. The delegation guidance
covers capacity, exclusive ownership, the task Root can perform in parallel,
and the expected integration result. The component history records a live
cloud run and the compatibility checks. [Pipeline history](tools/intent-tool-pipeline/CHANGELOG.md)

## 2026-11-26 - ITP-20261126-CLAUDE-WINDOWS - Refresh the Windows transfer package

- Publish the [Windows transfer snapshot](deliverables/ITP-4e6a6bd-windows.zip)
  of `4e6a6bd`, its checksum, and the [installation guide](deliverables/WINDOWS_MIGRATION.md).
  The ZIP includes a local installer for nine skills and six Claude agents,
  using Windows-compatible file copies and destination-selected model settings.
- The installer preserves tracked procedures, Python runtime, role IDs, and
  control `1.2` bindings. Existing runs and the historical seed retain their
  original paths and evidence.
- Verified ZIP extraction, SHA-256, Git integrity, generated registration
  and links, both CLI help commands, and ten focused Python tests. Live Claude
  dispatch and Windows execution remain unverified.

## 2026-11-21 - ITP-20261121-STAGE-OWNERSHIP - Specialist questions and implementation delegation

- Apply the approved Workflow A/B ownership revisions. Realizer and Contractor
  correct source-resolved omissions in their own artifacts and give Root the
  evidence, consequences and supported recommendation for outstanding questions.
  Root resolves issues within existing authority and brings material user-reserved
  choices to the user. The specialist records the resulting decision and reassesses
  readiness using the existing artifact and bounce-back records.
- During authorized Workflow B implementation, Root may delegate bounded changes
  in isolated workspaces. For parallel work, Root identifies work it can complete
  against the agreed interface and an observable integration check. Root owns
  integration in the official product tree and runs the integrated tests before
  requesting implementation PASS. The Verifier retains independent judgment.
- Applies to the delegation policy, governed skills and common bounce-back
  procedure. Control `1.2` uses the existing compatible recovery and fresh
  assignment procedure for changed bound instructions.
- The 39 delegation, role procedure and build skill tests passed. Scenario review
  covered a source-resolved omission, recovered prior decision, and new user preference,
  plus a parallel parser and UI change, unsettled interface, evident small fix,
  and substantial standalone assignment. In an isolated worker trial, Root
  completed the caller against the agreed interface, reviewed the parser change
  and passed the integrated empty, malformed and valid input checks. A full
  governed product run with live specialists was outside this fixture.

## 2026-11-17 - DELEGATION-20261117-GPT62 - Upgrade active agent models

- Move the six active custom agents to `gpt-6.2-astra` or `gpt-6.2-sol`
  according to their previous model family. Set the project subagent default
  to `gpt-6.2-sol` and use it in both built-in worker rules. The available
  GPT-6.2 models do not include a Terra variant.
- Preserve reasoning levels, role instructions and write boundaries.
  Retired configurations and original seed and release records retain
  their historical settings.
- All 17 agent delegation policy tests passed. TOML comparison confirmed
  that only model values changed, and the role table matches the configuration.
  Fresh-session discovery and live model dispatch were not tested.

## 2026-11-04 - DELEGATION-20261104-WORKERS - Synchronize built-in worker policy

- User requested syncing the Nexus_AI delegation policy to this repository.
  Source: `cyvoid1991-afk/CDAX-study`, commit
  `5d4055e9b5059ee698808784f766b1ce7811b2fb`, `.agents/delegation-policy.md`.
- Replace Luna with Terra and remove low effort in both active worker rules:
  Sol/Terra with medium/high. Preserve Sol/high defaults, custom roles,
  delegation authority, Root ownership and verifier independence.
- This is a post-seed source maintenance revision, not a new seed or release.
  Preserve original manifests/provenance and document their initial-snapshot
  scope in README and SOURCE_IDENTITY. No automatic run migration or new gates.
- Verification: initial manifest-listed bytes matched before editing; synchronized
  policy text, duplicate-rule agreement, local links, protected metadata hashes,
  changed-path scope and whitespace checked. Live dispatch, model access and
  executable tests are NOT_RUN; no executable source was changed.

## 2026-11-01 — ITP-PUBLIC-0.3.0-rc.1

**The initial public candidate publishes a curated, rebuildable ITP operational
seed from the current inventoried Nexus_AI working tree.** It preserves the nested
runtime layout and shared skills/role definitions, and replaces general Nexus_AI
root navigation with public installation, policy and provenance documents.

| Change | Compatibility and boundary |
| --- | --- |
| Public bundle/component VERSION `0.3.0-rc.1` | Original source VERSION and hashes are recorded in generated provenance; control revision remains a separate identity |
| Curated root docs, ignore policy, setup and distribution guides | No private workspace, unrelated research/experiments, checkpoints or archives are included |
| Explicit public inventory, pruned exact document policy and overlays | Source-only historical references remain disclosed; original component history/manifests are preserved |
| Two public-layout assertions replace Nexus-layout test assertions | Runtime assertions and operational procedure bytes remain unchanged |
| Deterministic builder and public profile tests | Fresh integrity, extraction/rebuild, boundary, CLI/procedure tests are executable acceptance checks; documentation is not their result record |

New runs inherit the authorized default control `1.2`; explicit `1.1` remains
compatible and new legacy `1.0` requires explicit selection. Existing runs are not
included or migrated. This is a candidate public assembly, not a clean upstream
commit, independent live-agent verification or new product release authorization.
Actual publication validation belongs in the external delivery record; this
preserved candidate document makes no unperformed-test claim. Historical component
changes are in [the retained tool history](tools/intent-tool-pipeline/CHANGELOG.md).

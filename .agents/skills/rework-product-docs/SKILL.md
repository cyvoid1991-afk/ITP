---
name: rework-product-docs
description: Shorten and reorganize existing product documentation so readers can find the right information in the order they need it. Use when instructions are long, scattered, repetitive, or hard to navigate, or when a task path has broken links or missing steps. Edit the maintained docs while preserving product behavior and documented conditions.
---

# Rework Product Documentation

Start with the product location and the documentation in scope. Use applicable
`AGENTS.md` or `CLAUDE.md` instructions as the environment requires. Preserve
existing instruction ownership and skill discovery paths. Work on maintained
documentation and preserve product code, user data, and release history.

## Workflow

1. **Inventory the docs.** Start at the current entry points and list the
   maintained guides they route to. Look for repeated explanations, unrelated
   tasks mixed together, long passages that delay the next action, broken links,
   and essential facts missing from a path. For example, setup in two guides
   can drift and leave readers with conflicting prerequisites.
2. **Choose representative tasks.** Use actual requests when available and
   label invented ones hypothetical. Before editing, note each task's current
   entry points, required conditions, working directory, action, and expected
   result. Include existing direct links affected by the edit. For runnable
   paths that will change, capture the result with a safe representative input
   when possible. For example, record the output and warnings when rendering a
   saved result from the documented directory.
3. **Gather what each task needs.** Collect prerequisites, inputs, commands,
   options, defaults, paths, side effects, warnings, and result checks as relevant.
   Start with the docs. When moving or changing runnable instructions, check
   the relevant tool entry point, help, or linked code for the details that
   affect execution. Follow the code only as far as needed to confirm the
   claim. For example, check the flag in CLI help and read its handler if help
   leaves the default unclear. Use existing tests or samples where they help.
   Mark unresolved facts on the affected path and continue with supported paths.
   If evidence conflicts with a documented commitment, record both and flag the
   decision needed. See [edge cases](references/examples.md) when needed.
4. **Prepare the revised docs separately.** Preserve the active originals at
   their current paths and keep a recoverable copy of the affected originals
   and their paths. Use file copies when version control cannot recover the
   exact starting files. Draft in a separate location with the intended
   relative layout. Put task selection and essential shared conditions at
   the entry point. Keep each fact in one
   authoritative place and link to required conditions before the action from
   every affected entry point. For example, link to setup in the render guide
   itself so readers who open it directly see it before the command. Keep a
   short, cohesive guide in one file when splitting adds clicks. Check incoming
   links, relative code or example paths, and stated working directories after
   moves. Preserve what requirements, commands, and results mean. Use the
   [layout guide](references/usage-design.md) for complex splits or moves.
5. **Verify use and reading effort.** From each selected entry point, use only
   the revised docs and their documented inspection steps to find the action,
   its conditions, and its result check. When the route to executable
   instructions or conditions changes, run the documented procedure with the
   same safe input when possible, even if the command text stayed the same.
   Compare relevant outputs, warnings, and side effects with the earlier
   behavior. For example, check that rendering creates the expected file
   without modifying the saved result. Repair newly introduced gaps and recheck.
   Then compare the reading and navigation needed for the same task. Use the
   [review guide](references/review.md) for comparison details.

## Finish

Replace the active docs only after the checks required for the affected paths
pass. Keep the originals recoverable until the installed paths are checked.
If a required check fails or cannot run, keep the current docs active and report
what the draft still needs. Restore the originals if the installed check fails.
Report the paths walked, reading effort, verified behavior, and any pre-existing
failures or unverified steps. Explain added reading needed for correctness.
Keep adequate guidance intact and state what you checked when no edit is needed.

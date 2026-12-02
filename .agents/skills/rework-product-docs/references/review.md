# Review changed reading paths

Use this guide to compare the old and revised paths for the same task.

1. **Walk the paths as a reader.** Use the same request and starting inputs.
   Follow the docs from the normal entry and affected direct links. Find the
   prerequisites, action, and result check without relying on what you learned
   from code. Resolve relative links and anchors, including links to code.
2. **Check execution and meaning.** Match each version's documented setup and
   working directory. Use the same tool version and input with isolated outputs.
   Compare relevant exit status, output location and meaning, warnings, and side
   effects. For example, confirm the moved rendering guide reaches the command,
   produces the same units, and preserves the original saved data. For wording
   changes that leave the action and its route intact, a walkthrough suffices.
3. **Record gaps and repair regressions.** Note known pre-existing failures or
   missing baselines. If a run is unsafe or unavailable, record the step you
   could not run and the tool, code, or test evidence you checked. Keep any
   unresolved discrepancy visible on its path. Rerun checks after repairs.
4. **Compare reading effort.** For the same task, record files or sections
   loaded, unrelated material skipped, and any hops or backtracking. Count the
   full file when the reader's tool loads it even for an anchor link. Use the
   same loading and counting method for both versions if reporting a number.

A shorter path must still reach the needed action and result check with the
required information intact, or make a supported stop clear.

## Replace the active docs after verification

- Keep the current docs in use while reviewing the draft. Preserve the exact
  starting files and their relative paths, including local edits. A separate
  copy of the affected files is enough when there is no Git history. Stage
  the draft outside normal document or skill discovery and check links against
  the intended final layout, including links to code and unchanged files.
- After the required checks pass, confirm the originals did not change during
  review. Install the reviewed files and link changes together. Recheck entry
  points and affected links in their final locations. Keep the original copy
  until this check passes. If installation fails, restore the affected originals
  and remove any newly installed draft files from the active paths.

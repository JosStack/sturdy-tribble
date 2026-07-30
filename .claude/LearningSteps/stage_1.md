# Stage 1 Goal: Parallel branches via worktrees, no interference, merge at the end

**Goal:** Do two independent pieces of work on two branches at the same time, using
worktrees to keep them fully isolated — without ever touching `main`'s own working
directory — then merge both back into `main`.

## Steps

1. **Start clean on `main`.** Don't edit files directly on `main` at any point in this
   exercise — all work happens in worktrees.

2. **Create two branches**, each in its own worktree, off of `main`:
   ```
   git worktree add ../sturdy-tribble-greeting -b feat/greeting
   git worktree add ../sturdy-tribble-status -b feat/status
   ```

3. **Work on them independently.** Make a small, non-overlapping change to
   [app/main.py](../../app/main.py) in each worktree, e.g.:
   - `feat/greeting` worktree: change the `"message"` text in the `/` response.
   - `feat/status` worktree: add a new field (or a second route) to the response.

   Keep the two changes non-overlapping on purpose — the goal here is worktree
   mechanics, not merge conflict resolution.

4. **Run `uv sync` in each worktree** (its `.venv` isn't shared), then run both apps at
   once on different ports to confirm they're truly independent:
   ```
   uv run uvicorn app.main:app --port 8001   # in the greeting worktree
   uv run uvicorn app.main:app --port 8002   # in the status worktree
   ```
   Confirm editing one worktree never shows up in the other, and `main`'s checkout
   stays untouched throughout.

5. **Merge both branches into `main`**, from the main worktree:
   ```
   git checkout main
   git merge feat/greeting
   git merge feat/status
   ```

6. **Clean up:**
   ```
   git worktree remove ../sturdy-tribble-greeting
   git worktree remove ../sturdy-tribble-status
   git branch -d feat/greeting feat/status
   ```

## Success criteria

- `main` ends up with both changes merged in.
- No merge conflicts blocked progress.
- At no point before the final merge was `main`'s own working tree modified directly.

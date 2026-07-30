# sturdy-tribble

A minimal FastAPI app. The app itself is intentionally trivial — the real purpose of this
repo is to be a sandbox for learning **git worktrees**, in two stages:

1. First, explore plain `git worktree` mechanics by hand (this section).
2. Once that's comfortable, layer Claude Code on top to run multiple agentic sessions
   against separate worktrees in parallel (see "Stage 2" below).

Don't jump to Stage 2 until Stage 1 workflows (create, list, switch, remove, merge) feel natural.

## App

- Entry point: [app/main.py](app/main.py) — a single `FastAPI()` instance with one `GET /` route.
- Run it: `uv run main.py` (uses `uvicorn` with `reload=True`, serves on `0.0.0.0:8000`).
- Dependency management: `uv` (see [pyproject.toml](pyproject.toml) / `uv.lock`). Use `uv add <pkg>` to add deps, `uv sync` to install.
- No tests, no DB, no config beyond what's in `pyproject.toml` — keep it that way unless a worktree experiment specifically calls for more.

## Stage 1: git worktree, manually

A worktree checks out a second (or third...) branch into its own directory, sharing one
`.git` history but giving each checkout independent files on disk — no stashing or
branch-switching needed to work on two branches at once.

Practice the core commands directly:

```
git worktree add ../sturdy-tribble-feat-x -b feat/x   # create a new worktree + branch
git worktree list                                     # see all worktrees
git worktree remove ../sturdy-tribble-feat-x           # remove one when done
```

Things worth experimenting with by hand before automating anything:

- Each worktree needs its own `.venv` and dependency install (`.venv` is git-ignored, not
  shared) — run `uv sync` after creating a new worktree.
- `main.py` hardcodes port 8000, so only one worktree's server can run at a time on that
  port — try overriding it per-worktree (`uv run uvicorn app.main:app --port 8001`) to run
  two servers concurrently.
- Make edits in one worktree, commit, then merge or rebase them into another branch's
  worktree — see how git handles it since both share history.
- Try removing a worktree that still has uncommitted changes and see what git does.

## Stage 2: Claude Code parallel agentic workflow

Once Stage 1 feels solid, use Claude Code to run parallel sessions across worktrees:

- Open a separate Claude Code session per worktree directory — each session's file edits,
  shell commands, and git operations stay scoped to its own worktree.
- From within a single session, the `EnterWorktree` / `ExitWorktree` tools can create and
  switch into a worktree in-session instead of shelling out to `git worktree add` manually.
- Since branches share the same underlying `.git`, avoid rewriting shared history (rebase,
  force-push, branch deletion) from one worktree while another session is mid-task on a
  different branch — confirm with the user before any of that.
- Merge conflicts get resolved the normal way once one branch merges into another —
  worktrees don't change git's merge semantics, just where files live on disk.

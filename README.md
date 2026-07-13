# Prj Research

Integration test bed for the Hermes ↔ Claude Code control plane (Plane A).

This repo is managed by Hermes as a Project. Tasks are dispatched from a bound
Feishu group; each task runs in an isolated git worktree, commits to a
feature branch `<slug>/<task-id>`, and is pushed on `/task done`. `main` is
never written to directly.

See `/home/icer/iSetHermes/docs/adr/` for the design decisions.

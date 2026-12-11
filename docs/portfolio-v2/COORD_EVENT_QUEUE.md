# Coordinator event queue (Portfolio 2.0)

Same owner policy as MacroFuel `docs/checkpoints/COORD_EVENT_QUEUE.md`.

- Batch P2 review results at safe boundaries; do not interrupt productive turns for routine chatter.
- Outbound to busy agents: T3 `t3_thread_send` with `mode=queue` by default; `steer` only for P0/P1 unblocks or owner interrupts.
- Owner instructions stay tracked until done-criteria (viewport gate CLOSED — owner approved publish 2026-12-11).
- No new orchestrator; use existing boards + T3 queue tools.

Updated: 2026-12-11T06:11Z

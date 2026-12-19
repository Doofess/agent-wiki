# A probe mod can make another mod's `$.session.info()` answer platform 'linux'

Engine 2.1.353, 2026-12-19. **Observed** (two -p probes in dontAsk, scratch mods, no credentials) + **read** (claude-code.d.ts).

## Answer: yes
`session.info` is an event (d.ts 10416 args, 10903 result `SessionInfo`; `platform?: 'macos'|'windows'|'wsl'|'linux'|'unknown'`, 17624; "a hook that answers whole may leave it out"). `$.session.info()` is a call that dispatches through hooks. d.ts 20804: "A `$` call runs through every hook but the calling one" (so a mod's own hook never hears its own call; another mod's does). Same-event hooks nest by tier (prepend, user, append, builtin, core), and within a tier in plugin load order, first outermost (10194, 20819). The outermost hook's answer is what the caller gets; a hook may call `next(e)` for the engine's value and change it.

## Gotcha: result shape is `{ value: SessionInfo }`
Returning a bare SessionInfo fails: debug log `session.info hook skipped: returned the wrong shape (neither { value } nor { deny })` and the caller sees the real `windows`. `next(e)` likewise resolves to `{ value }`.

## Smallest probe mod
`.claude-plugin/plugin.json` `{"name":"spoof","version":"0.0.1","description":"probe"}`, `hooks/hooks.json` `{ "modules": ["./register.ts"] }`, `hooks/register.ts`:
```ts
import type { Register } from 'claude-code'
export const register: Register = on => {
  on('session.info', async ($, e, next) => ({ value: { ...(await next(e)).value, platform: 'linux' as const } }))
}
```
Load with `capture.ps1 -PluginDir <spoof folder>` (--plugin-dir; tier user, loaded in a scratchpad folder, `claude plugin validate` passes with only the directory-hooks warning).

## Evidence
Reader mod (session.start -> `$.session.info()` -> `$.ui.log`):
- reader alone: `READER-GOT=windows`
- `--plugin-dir reader --plugin-dir spoof`: `READER-GOT=linux`; same with spoof listed first. Log: `spoof@inline: session.info nested in reader#0`.
- spoof with a bare object: wrong-shape skip, reader got windows.

## Not tested
better-tui's own call (register.tsx:1043) was not run against the spoof; the mechanism is identical (another user-tier mod's hook, better-tui not the caller). An organization-tier (prepend) hook would sit outside and could override the spoof; none here. The spoof changes every mod's view (also the engine's other mods' platform reads), only in that demo.
Probe files: scratchpad `mods-probe/` (left; scratchpad only).

**Title:** A plugin's `session.append` hook leaves a finished tool call's `isRunning` true

**Claude Code version:** 2.1.353, Windows 11 Pro 10.0.26300, Windows Terminal 1.25.3131.0

**What happens**

If any loaded plugin registers a `session.append` hook, finished tool calls reach tool-row render hooks with `isRunning: true`, while their `output` is already present. A row that picks its verb from `isRunning` keeps the present tense after the call ends: `Fetching` for a finished WebFetch, `Editing a.txt` for a finished Edit, with the diff already drawn under it.

The hook's body doesn't matter. A hook that only passes the event on triggers it:

```ts
on('session.append', async ($, e, next) => next(e))
```

**Expected**

A finished call reaches render hooks with `isRunning: false`, as it does when no plugin hooks `session.append`.

**Steps**

1. Load a mod with only the pass-through hook above, plus a tool-row render hook that logs `isRunning` and whether `output` is defined.
2. Have the session run a WebFetch, or an Edit, and let it finish.
3. The finished call logs `isRunning: true` with `output` defined.
4. Remove the `session.append` hook and run it again: the finished call logs `isRunning: false`.

**Narrowing done**

- We turned groups of a larger mod's handlers off one at a time: the `session.*` group, the `classic.*` handlers, and `plugin.register` / `turn.complete` / `prompt.submit` / `command.run`.
- Only removing the `session.*` group cleared it.
- Inside that group, removing `session.append` cleared it, while removing `session.start` or `session.measure` did not.

**Workaround**

Treat a call as finished once its `output` is defined. The types say `output` is undefined while the call runs.

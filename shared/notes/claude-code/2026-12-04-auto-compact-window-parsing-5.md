# modelSettings key matching: tails and left prefixes (engine 2.1.336, 2026-12-04)

For claude-setup #173 (leftovers of #171). Follows `...-parsing-2.md` to `-4.md`. Method as before: `claude -p --model <running> --setting-sources project --permission-mode dontAsk --disallowedTools Agent --settings <one-key file> --debug-file <log> "say ok"`, CLAUDE_CODE_* and CLAUDECODE/CLAUDE_PID unset, one key per run with `autoCompactWindow: 120000`. `effectiveWindow=100000` = applied; `380000` = not applied (the default; a control per running model gave 100000 with its own key). Scratch: `scratchpad/850343893581/scratchpad/acw9/` (`run1.sh`, `cases.txt`, `cases2.txt`, `results.txt`). Observed unless marked read.

## 4. The code, read from the binary (2.1.336)
Lookup key = `mP(model)` = `Xt(kt(bLe(model), {identity:true}))`, same `mP` for each settings key. `kt` -> `BE` -> `MS` -> `lU` (names are minified; they can change). In order:

```
MS(e){ ... e = Zgr(e.toLowerCase()); ... lU(e) }
Zgr(e){ return e.replace(/(claude-(?:[a-z]+-)?\d{1,2})\.(?=\d)/g, "$1-") }     // "claude-sonnet-5.5" -> "claude-sonnet-5-5", unanchored
lU(e){ catalog lookup cue(e) (exact provider ids);
       o = vu(e); if (tM(o)) return uU(o) ?? UE(o.base);                         // path A
       if (dst(e,"claude-fable-5-2")) ...; if (e.includes("claude-fable-5-1")) ...; "claude-fable-5", mythos likewise,
       if (e.includes("claude-opus-5-5")) return "claude-opus-5-5";              // path B: plain substring, first hit in
       if (e.includes("claude-opus-5"))   return "claude-opus-5";                //   this fixed list wins, no boundary
       ... opus-4-8, 4-7, 4-6, 4-5, 4-1, /claude-opus-4(?!-\d(?!\d))/ -> opus-4-0,
       if (e.includes("claude-sonnet-5-5")) ... "claude-sonnet-5" ... sonnet-4-x ... haiku ... claude-3-x ...
       return UE(e) }                                                            // UE: strip trailing [1m]/[2m], then -\d{8}$
vu(e){ t = e.trim().toLowerCase(); if(t===""||/\s/.test(t)) return null; t = t.replace(/\[[12]m\]$/,"");
       t = t.slice(t.lastIndexOf("/")+1)  (if any "/"); Bedrock/Vertex prefix handling;
       o = w(t)   // w: /^claude-([a-z]+)-(\d{1,2})(?!\d)(?:-(\d{1,2})(?!\d))?/  ANCHORED at the start (and a legacy claude-<n>-<family> form)
       if(!o) return null;
       i = t.slice(o.base.length); if (i!=="" && !/^[-@]/.test(i)) return null;
       trailer = Efl(i) ? none : i }                                             // Efl: /^(?:-fast|-latest)?(?:-v\d{1,3}@\d{8}|[-@]\d{8})?(?:-v\d{1,3}(?::\d{1,3})?)?$/
tM(o) = (o !== null && o.trailer === undefined)
```
So: path A (the id is at the very start, followed by nothing, `-fast`/`-latest`, a date, or `-vN`) returns the id exactly, so `claude-sonnet-5-1` is Sonnet 5.1, a different model (`w` reads one or two digits as the minor). Anything else (a left prefix, a tail `vu` rejects or calls a trailer) falls to path B, the substring chain, where the id is simply "the first list entry contained in the string". Path B has no right boundary, so a longer id of the same family is ruled out only by the chain order (`claude-opus-5-5` is tested before `claude-opus-5`). `Zgr` runs first, on both the running model and every key, whatever the position.

## 1. `.<digit>` tail (observed)
| Running | Key | Result |
|---|---|---|
| claude-sonnet-5 | `claude-sonnet-5.5` | NOT applied (380000): Zgr turns it into `claude-sonnet-5-5` |
| claude-sonnet-5 | `claude-sonnet-5.1` | NOT applied (it is `claude-sonnet-5-1`) |
| claude-sonnet-5 | `claude-sonnet-5.5[1m]` | NOT applied |
| claude-sonnet-5 | `claude-sonnet-5-5.5` | NOT applied (the id is `sonnet-5-5`) |
| claude-opus-5-5 | `claude-opus-5-5.1` | applied (Zgr needs the dot right after the MAJOR; here the dot follows the minor, so path B finds `claude-opus-5-5`) |
| claude-opus-5-5 | `claude-opus-5-5.1[1m]` | applied |
| claude-opus-5-5 | `claude-opus-5.5` | applied (Zgr: `claude-opus-5-5`, an equal id) |
| claude-opus-5.5 (running) | key `claude-opus-5-5` | applied; running `claude-sonnet-5.5` with key `claude-sonnet-5-5` and the reverse: applied |
So a dot straight after the major is the same as `-`; a dot after the minor is just a tail.

## 2. Other tails (observed), running claude-sonnet-5 or claude-opus-5-5
All applied: `claude-sonnet-5_5`, `claude-sonnet-5-x`, `claude-sonnet-5-latest`, `claude-sonnet-5-x[1m]`, `claude-sonnet-5[1m]-x`, `claude-sonnet-5x`, `claude-sonnet-5-1x` (path A fails on `x`, path B finds `claude-sonnet-5`), `claude-sonnet-5-123` (three digits, so no minor); `claude-opus-5-5_5`, `-5-5.5`, `-x`, `-latest`, `-x[1m]`, `-5.5[1m]`, `x`, `-v2`, `@20251101`, `[1m]5` (an inner `[1m]` is not stripped by the engine: `claude-opus-5-5[1m]5` still contains the id), `anthropic/claude-opus-5-5`.
Not applied: `claude-sonnet-5-5.5` (above); a key holding an EARLIER chain entry beside the id: running claude-sonnet-5 with `claude-opus-5-5-claude-sonnet-5`, `claude-sonnet-5-claude-opus-5-5`, `claude-sonnet-5-5-claude-sonnet-5` (all 380000): the chain order decides, not the position.
So the `_`, `-x`, `-latest`, `[1m]`-plus-tail cases all apply; `-N`/`-NN` ends a match (note -3) and `.N` right after the major does too (a different model).

## 3. Left prefixes (observed), running claude-opus-5-5 unless noted
`xclaude-opus-5-5`, `myclaude-opus-5-5`, `x-claude-opus-5-5`, a 38-character `xxx...-claude-opus-5-5`, `xclaude-sonnet-5` (running claude-sonnet-5), `x-claude-sonnet-5`: all applied. Running `xclaude-opus-5-5` (the CLI accepts it) with key `claude-opus-5-5`: applied; running `claude-opus-5-5` with key `xclaude-opus-5-5-x`: applied. Confirms -2 section 4: the left side is unbounded (path B substring, no anchor, no length cap seen up to 38 characters; `vu`'s 2048-character limit `h` is a separate check, not probed).

## Rule for `model_entry` (read + observed)
1. Apply `re.sub(r"(claude-(?:[a-z]+-)?\d{1,2})\.(?=\d)", r"\1-", s)` to the lowercased running model and each key (before the other steps). Then a dot right after the major is a hyphen: `claude-sonnet-5.5` is the id `claude-sonnet-5-5` (not `claude-sonnet-5`), and `claude-opus-5.5` equals `claude-opus-5-5`.
2. Then keep today's rule: a key matches when it contains the running id with nothing on the left bounded, and the next characters are not a digit or `-N`/`-NN` (N=1-2 digits, not followed by a digit). Every other tail (`.1` after the minor, `_`, `-x`, `-latest`, `[1m]`+tail, `x`) matches; any left prefix matches.
The bar differs from the engine today in one real case: `claude-sonnet-5.5` and `claude-sonnet-5.1` keys wrongly match a running `claude-sonnet-5` (also `claude-opus-5.5` is missed for a running `claude-opus-5-5`; rule 1 fixes both). Remaining junk differences, for the docstring's known limits: an inner `[1m]` (`claude-opus-5-5[1m]5`: engine applies, the bar strips it anywhere and then sees a digit); a key that holds an earlier chain family beside the id (`claude-opus-5-5-claude-sonnet-5` for a running Sonnet: engine says Opus, the bar says Sonnet); and the junk keys `-5-5-1`, `-5-5-0` of -3.
`install.ps1`'s `Get-AutoCompactRow` needs the same rule 1 if it matches by containing; not read here.

## Not probed
Bedrock/Vertex ids with tails; running models on the `claude-3-x` or `haiku` families; the 2048-character cap; whether a minified name (`Zgr`, `lU`) survives the next build (search `includes("claude-opus-5-5")` or `\.\(\?=\\d\)` to find it again).

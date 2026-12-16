# Windows Terminal font.face as a comma-separated fallback list (2026-12-16)

Product: Windows Terminal 1.25.3131.0 (this PC's version per the lead; `wt --version` printed nothing in my shell).

- Claim: yes, `font.face` takes a comma-separated list. Documented, from Preview 1.21 (v1.21.1272.0, PRs #16821, #16993, #16788): "`{profile}.font.face` now supports comma-separated face names, e.g. `Courier New, Cascadia Code PL, Bahnschrift`". Source: https://github.com/microsoft/terminal/releases/tag/v1.21.1272.0
- Drawing: first font is primary (metrics come from it); glyphs it lacks fall to later ones (PR #16821 is a wrapper around IDWriteFontFallbackBuilder). The release notes say the same. Stable release number of 1.21 not checked.
- `fontFace` (pre-1.10 spelling): not verified. Learn only says `font` object is 1.10+. It is likely the same string, but "not found" in sources.
- Learn page (profile-appearance) does NOT mention lists; it says "Accepts: Font name as a string" and falls back to Consolas if invalid.
- Parsing (documented, PR #16821 diff, `til::iterate_font_families`, src/inc/til/string.h): CSS-like. Splits on commas; `"` or `'` quote a name (quotes dropped; other quote type literal inside); backslash escapes next char; outside quotes whitespace is trimmed and collapsed; inside quotes spaces and commas are literal; empty entries skipped; an unclosed quote drops the last family.
- Settings UI (documented, same diff): writes the raw text box; suggestion picking joins as ", " (comma+space); never adds quotes. Autocomplete filters on text after the last comma; invalid names are listed in a warning.
- This PC: settings.json has `"face": "JetBrainsMono Nerd Font"` (single name). Read-only; no behavioural test run.

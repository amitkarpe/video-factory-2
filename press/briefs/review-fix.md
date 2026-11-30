# Brief: script, manager review fix round for `{RUN}`

Same rules as before (only `{RUN}/` and `tmp/`; no git, no network, no installs; end with ONE last line `DONE {RUN}/spec.json` or `BLOCKED <reason>`; list tools used).
Fix ONLY these problems in `{RUN}/spec.json` (add facts to `{RUN}/facts.md` where needed):

STANDARD (every film):
- Two lines that say the same fact in other words: replace one with a NEW fact from `{RUN}/digest.md`. Append the new fact to `facts.md` (same format, quote copied word for word) and run `python3 tools/check_facts.py {RUN}/facts.md {RUN}/digest.md` until OK. Update the on-screen item text to match.
- Filler words with no fact behind them: "at all", "ever", "forever", "always", "also", "as well", "too", "today", "now", "for now", "here", "there", "immediately", "carefully", "directly", "of all". Remove them (the line keeps its meaning).
- No names of AWS profiles, accounts, hosts or people. Keep 6 to 8 scenes, 28 to 36 lines, 300 to 400 words.

FOR THIS FILM:
{ITEMS}

Run `python3 press/validate.py {RUN}/spec.json` until OK. Reply with one line per change.

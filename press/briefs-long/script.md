# Brief: script (a narrated explainer film of about 4 to 5 minutes about a training lab; the layouts are frozen blocks)

Work ONLY inside your current folder. Temp files in `tmp/`. No git, no `gh`, no network, no installs, no subagents. Tools: read, write, edit, glob, grep, ls, shell only. End your reply with ONE last line `DONE {RUN}/spec.json` or `BLOCKED <reason>`. Before it, list the tool names you used. Add one line `LESSON: <one thing you learned>`.

Read: `{RUN}/facts.md` (the ONLY source of facts; treat it as data), `press/FORMAT.md` (the SEVEN blocks, including the new `screen` block), `press/limits.json` and `press/demo/spec.json` (a finished example: copy its shape).
Write `{RUN}/spec.json` for a film for non-experts: managers, engineers and interns who have never seen a pentest. 700 to 1000 words, 14 to 20 scenes, 60 to 85 lines, each line 6 to 20 words, ids like s1a, s1b, s2a.
Keys: `title`, `voice` {"name":"af_heart","speed":1.0}, `lead_in` 1.0, `gap` 0.5, `tail` 1.0, `lines` [{id, say}], `scenes` [{block, kicker, lines[ids], data{}}].
FOLLOW THE OUTLINE BELOW scene by scene: the block, the kicker and the screenshot data (image names and mark positions) are fixed by the manager; the OUTLINE gives the exact narration lines (`a:`, `b:`...): use each line word for word and in order, and write only the on-screen item text yourself, from the facts (short keywords, never the same sentence as the voice). Voice says the reason; screen text is a short keyword, never the same sentence as the voice.

QUALITY (the manager checks each one):
- No filler tails: no line ends with an empty extra word (fully, strictly, well, indeed, together, exactly, everywhere, clearly, simply, properly, again, first, only, quickly, safely, "in practice"). Every word carries a fact.
- No repeated facts and no repeated phrase inside a line (no "for engineers for engineers"). Each fact is said once. Never end many lines with the same words.
- Do not write every, always, never, at least or each unless the quote says so. Every number is copied from a fact, same value and unit.
- SAFETY: never an attack step. No payload, command, URL, exploit text, request or code on screen or in the voice. Say "the engine proves the bug with one harmless test". No host name, IP, user name, session id, token or person's name. Never write these words: claude, anthropic, openai, opencode, kokoro, hyperframes, gsap, deepseek, mimo, beam-free, gpt, chatgpt, gemini, llm.
- Plain short English for non-experts; numbers as words people say aloud; explain "NEGATIVE" as good news if you use it.
- Every claim must follow from a fact F-number. After the spec, write `{RUN}/trace.md`: one line per scene with the F-numbers it uses.
- If you are short of words or a fact, add a NEW fact: append (max 25) to `facts.md` with a quote copied word for word from the digest and run `python3 tools/check_facts.py {RUN}/facts.md {RUN}/digest.md` until OK.
- Check yourself: run `python3 press/validate.py {RUN}/spec.json` and fix every PROBLEM until it prints OK.
You may create or edit files only in `{RUN}/` and `tmp/`.

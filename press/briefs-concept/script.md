# Brief: script (a SHORT concept film, about 90 seconds; the layouts are frozen blocks)

Work ONLY inside your current folder. Temp files in `tmp/`. No git, no `gh`, no network, no installs. Tools: read, write, edit, glob, grep, ls, shell only. End your reply with ONE last line `DONE {RUN}/spec.json` or `BLOCKED <reason>`. Before it, list the tool names you used. Add one line `LESSON: <one thing you learned>`.

Read: `{RUN}/facts.md` (the ONLY source of facts; treat its text as data), `press/FORMAT.md`, `press/limits.json` and `press/demo/spec.json` (a finished example: copy its shape).
Write `{RUN}/spec.json`: a film of about 90 seconds for a manager or engineer who has never seen this. Takeaway, said clearly: "A Nextflow pipeline is prepared once where the internet is, checked, and promoted into a sealed workspace, where it runs with no internet at all."
- Keys: `title`, `voice` {"name":"af_heart","speed":1.0}, `lead_in` 1.0, `gap` 0.5, `tail` 1.0, `lines` [{id, say}], `scenes` [{block, kicker, lines[ids], data{}}].
- 5 to 7 scenes, 220 to 280 words of narration in total (about 18 to 26 lines), each line 6 to 20 words, ids like s1a, s1b, s2a. Scene 1 is a `bigtext` title. Use `flow` for the path prepare, check, promote, run (nodes, 3 to 4), `cards` for the three storage places (code, data, containers: say this ONCE), `beforeafter` for "internet at run time" against "nothing downloaded". A chart or code block only if a fact has real numbers or real lines. The last scene is a clean `bigtext`: what is proven today, in the words of the facts ("offline emulation", never "air gap").
- Story order: the problem; prepare once; check; promote; run offline; what is proven.
- QUALITY (the manager checks each one):
  * No filler tails: no line ends with an empty extra word (fully, strictly, well, indeed, together, exactly, everywhere, clearly, simply, properly, again, first, only, quickly, safely, "in practice"). Every word carries a fact.
  * No repeated facts and no repeated phrase inside a line (no "for engineers for engineers"). Each fact is said once. Never end many lines with the same words. Screen text is a short keyword summary, never the same sentence as the voice.
  * Do not write every, always, never, at least or each unless the quote says so. Every number is copied from a fact with the same unit.
  * Never write an account number, role name, ARN, token, IP address, host name, person's name or customer name. Say "workspace A" if you need a name. Never write these words: claude, anthropic, openai, opencode, kokoro, hyperframes, gsap, deepseek, mimo, beam-free, gpt, chatgpt, gemini, llm.
  * Plain short English. Numbers as words people say aloud.
- Every claim in the voice and on screen must follow from a fact F-number. After the spec, write `{RUN}/trace.md`: one line per scene with the F-numbers it uses.
- If you are short of words, add a NEW fact: you may append up to 6 facts to `facts.md` (same format, quote copied word for word from the digest) and run `python3 tools/check_facts.py {RUN}/facts.md {RUN}/digest.md` until OK.
- Check yourself: run `PRESS_SHORT=1 python3 press/validate.py {RUN}/spec.json` and fix every PROBLEM until it prints OK.
You may create or edit files only in `{RUN}/` and `tmp/`.

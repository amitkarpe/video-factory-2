# Review: ai-usage-hq (digest.md is the only source)

Reviewer: Kiro, read-only. Read: digest.md (all of it), facts.md, spec.json, trace.md. Faults are numbered 1 to 21 across the checks. Ids in brackets are voice line ids or scenes (scene numbers follow the order in spec.json).

## Check 1: numbers against the digest text

Numbers that match (value, unit, meaning), with the digest line:

- s2a "100 minus": "Show remaining capacity (100 minus `usage_percent_used`) as a rounded whole percentage in the capacity view."
- s2c and scene 2 card, 75 to 100 and below 25: "🟢 75–100% · 🟠 50–74% · 🟡 25–49% · 🔴 below 25% · ⚪ old or not read"
- s3a and scene 3, 09:00 SGT: "The existing single Mac job refreshes and publishes at 09:00 SGT." (value ok; the word "every day" is fault 8)
- s5a and chart title, 20 to 30 Nov: "| Days | 2 to 30 Nov | 20 to 30 Nov |" (Workspace 2)
- s5b and chart, 7,819: "| Biggest free model | Zen DeepSeek free, 782 req | Go Hy4 Flash free, 7,819 req |"
- s5c and chart, 6,120: "| Go DeepSeek V4.1 Flash | 11,104 req, $19.75 ($1.78 / 1,000) | 6,120 req, $11.02 ($1.80 / 1,000) |"
- s5d and chart, 815, 4x, 38%: "| DeepSeek V4 Pro (now banned) | 99 req, $1.03 | 815 req, $5.71 (counts 4x: about 38% of the pool) |"
- s6a, $60: "Go has a $60 pool; each model counts by a weight = 60 / its monthly limit."
- s6b, 20%, 50%, Monday 08:00: "5-hour cap = 20%, weekly = 50% (resets Monday 08:00 SGT)."
- s6c, 50: "Go DeepSeek Flash is capped at 50 requests a minute per workspace (request log)."
- s6d, 109 and 30 Nov: "Workspace 2 hit 429 after 109 free requests on 30 Nov."
- s7c, twice: "**Stop a job** if it costs more than twice its estimate."

Faults:

1. [s6b, scene 6 card 2] "twenty percent" and "fifty percent" have no stated base. The digest line does not say 20% of what. Fix: say "of the pool" only if the source says so; otherwise write "caps: 20% per 5 hours, 50% per week" and mark the base as read from the line above.
2. [s6a, scene 6 card 1] "$60 pool" reads as money spent. The digest counts allowance at list price: "The $211.74 was Go allowance at list price, not card charges". The plan costs "Go · US$10/mo". Fix: "a $60 allowance pool, counted at list price".
3. [s6d, scene 6 card 4] The 109 belongs to the Zen shared bucket: "Zen free models share one daily bucket, about 100-200 requests a day". The biggest free model in the same workspace was Go Hy4 Flash free, with 7,819 requests (scene 5). "Free: refused after 109" contradicts the chart on screen. Fix: "Zen free models share a daily bucket of about 100 to 200 requests; one workspace hit 429 after 109 on 30 Nov."
4. [s7c, scene 7 "Stop at 2x estimate"] The number is right, but the scope is wrong. The quote comes from the 3 to 10 Dec plan for jobs on the paid Claude API key, and the digest says "A plan only: no job is started." The film says "On paid credit, stop any job", and the viewer will link it to the paid flash model. Fix: "In the credit-burn plan, stop a job that costs more than twice its estimate", or drop the line.
5. [s5d, chart note] "the pool" is not defined until scene 6, and it means Workspace 2's pool: "DeepSeek V4 Pro (815 requests) used about 38% of Workspace 2's pool." The model is also "now banned", which the film leaves out. Fix: swap scenes 5 and 6, or say "of the shared paid pool".

## Check 2: claims beyond the digest or the quote

6. [s2b, scene 2 card "Always with its timezone"] "Every" and "Always" go further than "Record the reset time with its timezone." The digest also says "Use `unknown` when the timezone or reset is not shown" and "Kiro's reset is date-only: no hour is invented." Fix: "Each reset time is recorded with its timezone, or marked unknown."
7. [s2a] "Each row shows capacity left" is wrong for OpenCode: "OpenCode's Recorded left remains blank." Old rows still show a percent, marked old. Fix: "Rows show capacity left as a whole percent, except OpenCode."
8. [s3a, scene 3 code line 1] "Every day" and "each account" go further than the digest. Daily is limited: "If the Mac is asleep, publication can be delayed...; if it is off or logged out, do not promise a 09:00 update." Not every account is read: "No universal API reports all vendors' subscription quotas", OpenCode "remaining capacity stays unknown", and the Google plans are "not read by the daily job". Fix: "A job on one Mac refreshes the readable accounts at 09:00 SGT."
9. [s1b, scene 1 tag "Not a monitor"] The quote says "It is not a continuous monitoring or automatic fallback service." "Never" is stronger than the quote, and "Not a monitor" drops "continuous", so scene 1 contradicts scene 3 (a daily read). Fix: "It is not a continuous monitor or an automatic fallback service." Tag: "Not a continuous monitor".
10. [Scene 1 title "How AI usage stays under limits", head "Keeping AI usage in limits"] No digest line says the repository keeps usage within limits. The purpose line is: "maintain one small, secret-free registry of AI provider capacity, fallback readiness, and confirmed dictation aliases." Fix: "How AI capacity is tracked".
11. [s4a] The digest limits the owner rule to OpenCode worker runs: "Owner rule (Amit, 30 Nov 2026): **always start free**, move to Go DeepSeek Flash after the free limit." "The owner's rule for work" reads as a rule for all work. Fix: "For OpenCode workers, the owner's rule is: always start free."
12. [s6b, s6c] The 20%, 50% and 50-per-minute figures come from Grok's analysis of the logs ("(Grok, from the request logs)", "(request log)"), not from a vendor page. The film states them as plan rules. Fix: say "seen in the logs", or keep them and add the source on screen.

## Check 3: repeated facts

13. [s4a, s4b, s4c] One fact is said three times ("start free", "stay free until the limit", "then move to paid"). The flow screen shows it a fourth time. Fix: one line, "Start on a free model; after the free limit, move to the paid flash model." Cut s4b.
14. [Scene 1] Screen sub "One small registry, no secrets" repeats s1a word for word. Tag "Not a monitor, no auto-switch" repeats s1b. Fix: show different facts on screen (for example "providers.json").
15. [Scenes 2, 3, 6, 8] The screen repeats the voice in nearly the same words: scene 2 cards = s2a to s2c; scene 3 code lines = s3a to s3d, plus the note "Two files change, nothing else" = s3c; scene 6 cards = s6a to s6d; scene 8 head and sub = s8a and s8b. Fix: voice gives the reason, screen gives only the number or the file name.
16. [Scene 5] Chart note "815 requests used about 38% of the pool" repeats s5d and the bar. Fix: drop the note, or drop the "yet used about thirty-eight percent" half of s5d.

## Check 4: filler at line end

none. No line ends in fully, strictly, well, indeed, together, clearly, simply, properly, again, first, quickly or safely. (s4b is repeat, not end filler: see 13. "Two files change" in the scene 3 note is stronger than "when they change": see 15.)

## Check 5: last scene

17. [s8a, scene 8 "Your first step"] The fact is for agents, not for a new person: "Every agent must read, in order: 1. `AGENTS.md` 2. `providers.json` 3. `dictation-aliases.json`". The voice says "the registry file" (one file) and "your", so a new human viewer is told a first step that is an agent rule. The digest gives a human start: "`README.md` | Amit: one screen, what is active and what to do". Fix: "A new agent reads AGENTS.md, then providers.json, then dictation-aliases.json. A person starts with README.md."
18. [s8b, scene 8 sub] The scene is not clean: two ideas (first read, and a routing recheck), and "routing" is never explained. s8b is a rule, not a first step. Fix: move s8b to scene 7 or drop it, and end on one first action.

## Check 6: chart

Unit: requests only (ok). Bars: 3 (ok). Values 7,819, 6,120 and 815 all match the digest.

19. [Chart note] The note adds a second unit (percent of pool) to a requests chart, and 815 is the smallest bar, so the picture says "small" while the note says "38%". Fix: move the 38% to scene 6, or drop it.
20. [Chart kicker "One workspace's requests", bar "Free model"] The three bars add to 14,754 of "16,433" requests, and the free bar is only the biggest free model. Fix: kicker "Three models, one workspace"; label "Biggest free model".

## Check 7: contradictions

21. [s1b versus scene 4 and facts F2] Scene 1 says it "never falls back to another provider automatically". Scene 4 says work "moves to the paid flash model" after the free limit. The digest has an ordered worker rule: "1. `opencode/deepseek-v4.1-flash-free` ... 2. `opencode-go/hy4-flash-free` ... 3. `opencode-go/deepseek-v4.1-flash`". The registry is not a fallback service, but the worker script does move down the list. Fix: s1b "The registry itself does not switch providers"; s4 "The worker rule moves down the list."

Also, outside the 21 numbered faults, for the next fact-sheet pass (facts.md is not mine to edit): F4 says "Every", F6 omits the sleep and off caveat, F15 has no base for the percents, F22 says "a paid job" where the digest means the API-credit jobs in the 3 to 10 Dec plan. The digest dates also age the film: "OpenCode Go | Set to cancel on 20 Dec", "Hy4 Flash free 'until the end of the week' (OpenCode, 26 Nov)", so "free first, then paid flash" is true as of 30 Nov only. Fix: date the film "as of 30 Nov 2026".

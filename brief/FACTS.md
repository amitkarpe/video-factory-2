# ARTEX — approved fact sheet (shared by Factory 1 and Factory 2)

Approved by the chief of staff, 30 Nov 2026, 15:05 SGT. Based on Mitra's research
(`../artex/facts.md`), with safety fixes. Use only the claims in section 4 on screen
or in the voice. If you need a claim that is not here, leave it out.

## 1. What ARTEX is

- ARTEX is an open-source "AI autonomous penetration testing system". It has a Go
  back end and a web console. Licence: AGPL-3.0.
- It needs a database and one AI model (the "brain"). The brain is an outside model
  service. It is not inside ARTEX.
- The original GitHub project was taken down by its developer in early October 2026.
  Copies made by other people still exist.

## 2. Why it matters (the warning)

- In November 2026 the FBI published a warning about ARTEX. It said criminals used
  it in real attacks. Press reports linked it to bank breaches in South Korea.
- So ARTEX is a **dual-use tool**: the same engine can help defenders or hurt victims.
  That is why our lab only runs it sealed, against a copy we built ourselves.
- Do not show or say: how to get ARTEX, where copies are, attack steps, commands,
  payloads, targets, addresses or anyone's name.

## 3. How it works (plain English)

ARTEX is one engine with a few parts:

1. **Planner** — reads the goal and the allowed scope, asks the brain for a plan, and
   gives small jobs to workers. It decides; it does not touch the target itself.
2. **Workers** — each does one small step and writes back what it saw. By default
   there are 3 workers per task.
3. **Brain** — the outside AI model the planner and workers ask for reasoning.
4. **Target** — in our lab, exactly one deliberately vulnerable practice copy in Docker.

The loop: goal + scope → planner asks brain → plan → worker does one step → result back
to planner → repeat → findings.

The only stop for a running task is its time budget. A task can be paused or resumed.

## 4. Claims safe to show (and nothing else)

ARTEX itself:
1. ARTEX is an AI system that runs penetration tests on its own.
2. It is open source, under the AGPL-3.0 licence.
3. It has a planner, workers (3 by default) and one outside AI brain.
4. The original project was taken down in October 2026; copies still exist.
5. In November 2026 the FBI warned that criminals used it in real attacks.
6. A running task stops only when its time budget ends; it can be paused.

What our lab added (always say "our lab", never "ARTEX does"):
7. We build it from a frozen copy of the source. We never download a ready-made image.
8. The console is reachable only from the same machine.
9. The engine can reach only the brain. The practice target has no internet.
10. One named practice target per run.
11. A finding counts as proven only with raw proof **and** a rescan of the fixed copy
    that comes back negative. A script checks this, then a human checks the evidence.

## 5. One safe example (stages only)

A real lab run against a practice copy of a web server with one known bug:
scope locked → look around → try the weak spot → proof recorded → rescan of the fixed
copy says "negative" (the fix holds) → everything torn down to zero.
About 70 engine steps. The checking script passed it. No commands, payloads, IDs or
addresses on screen.

## 6. Three things an intern should remember

1. ARTEX is just the **engine**. The safety comes from the **lab around it**.
2. A finding is a **lead until it is proven**, and the fix is not done until a rescan
   says negative.
3. Because criminals used ARTEX, we keep it **sealed**: our own target, no internet,
   full evidence.

## 7. Must NOT say

- That ARTEX is "safe by default". Our lab makes it safe, not ARTEX.
- Any version number. ("v0.3.15" is only our lab's label.)
- That the brain is Claude, OpenAI or any named model.
- That ARTEX uses nmap, Trivy, nuclei or a six-agent pipeline.
- That a finding equals a proven attack, or any "success rate".
- Where to download ARTEX or its copies.

## 8. Screens you may use

Folder `screens/` next to this file. Both are **our lab's own tools, not ARTEX's
screens**. If shown, label them "Our lab's view".

1. `01-xray-planner-worker-fix.png` — the planner re-reads what a worker saved; the fix.
2. `02-wizard-cve-answer-honesty.png` — our lab wizard says "a lead until verified".

Do not use other ARTEX or lab screenshots. Draw diagrams in 2D instead.

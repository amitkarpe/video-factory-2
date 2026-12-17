
## OUTLINE for this film: "One bug, start to finish" (viewer: everyone; about 2 minutes). Tell one story from the proof documents in the digest (the product, its version, how long the run took, what the finding was, what the fix was, what the re-scan said). Use only numbers and names the facts prove.
1. `bigtext` kicker "One bug": head the product name and CVE if the facts give it, sub "From bug to fixed", tag a keyword.
2. `cards` (grid, 3 or 4 cards) kicker "The bug": the product and version, what it is in one plain sentence, how serious (severity in the facts), who could abuse it. No exploit detail.
3. `flow` (4 nodes) kicker "The cycle": Prove, Patch, Re-scan, Fixed. Voice: the story in order.
4. `screen` kicker "Bug proven": image `watch-proof.png`, marks `[{"x":49,"y":34,"label":"Bug proven"}]` (ONE mark only: two marks here overlap), note "One harmless test proves it". Voice: what proving means here, without any step.
5. `beforeafter` kicker "The fix": before t "Vulnerable" lines (the old version), after t "Fixed" lines (the fixed version, the patch). From the facts.
6. `chart` kicker "The numbers" ONLY if the facts give at least three numbers with one unit (for example minutes, requests, steps); else use `cards`. Every value copied from a fact, no percent mixed with counts.
7. `bigtext` kicker "The result": head "NEGATIVE = fixed", sub "The re-scan finds nothing", no filler. Last line says why this is good news.

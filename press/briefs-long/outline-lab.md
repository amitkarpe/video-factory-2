
## OUTLINE for this film: "Inside the ARTEX training lab" (viewer: managers and engineers; 4 to 5 minutes; 17 scenes). Use the narration lines EXACTLY (id then text). Scene blocks, kickers and screen data are fixed; you write only the on-screen item text, from the facts.
Scene 1 `bigtext` kicker "The lab": head "ARTEX training lab", sub "Learn from real bugs, safely", tag "An education lab".
s1a: This is a training lab where engineers learn from real software bugs.
s1b: Every bug is a real, public vulnerability that someone found and fixed.
s1c: Juniors and interns practice here, and managers can see how testing works.
s1d: Everything runs in a closed lab, away from real systems.
Scene 2 `cards` (grid, 4) kicker "What is inside": [h "7 categories" b "Product families"], [h "24 products" b "Real public CVEs"], [h "27 cycles" b "Curated lessons"], [h "Patched twin" b "Fixed version beside it"].
s2a: The lab has seven product categories, such as web, database and cloud.
s2b: Inside them sit 24 products, each one a real public vulnerability.
s2c: From these, 27 curated cycles are ready to study.
s2d: Every product runs as a practice copy, with a patched twin beside it.
Scene 3 `chart` kicker "By category": title "Products per category", unit "products", bars [Web/framework 8, DevOps/CI 3, Database 3, Cloud/container 3, API 3, Network/OS 3] (these exact labels and values), note "Plus 1 search platform".
s3a: Web and framework products are the biggest group, with eight.
s3b: DevOps and CI tools, databases, cloud tools, APIs and network services have three each.
s3c: Search is the smallest category, with a single product.
s3d: Older training copies remain as warmups, and they are not counted as products.
Scene 4 `cards` (grid, 4) kicker "Names you know": [h "Web" b "Django, Rails, WordPress"], [h "DevOps" b "Jenkins, Grafana, GitLab"], [h "Database" b "MySQL, Redis"], [h "Search" b "Apache Solr"].
s4a: The products have names you will know.
s4b: The web group includes Django, Rails and WordPress.
s4c: DevOps includes Jenkins, Grafana and GitLab.
s4d: Databases include MySQL and Redis, and search is Apache Solr.
Scene 5 `cards` (grid, 3) kicker "Three layers": [h "Database" b "Reaches the data engine"], [h "API" b "The machine interface"], [h "Web" b "The browser-facing app"].
s5a: A bug can sit at different layers of an application.
s5b: A database-level bug reaches the database engine itself.
s5c: An API-level bug sits in the machine interface that programs use.
s5d: A web-level bug sits in the part a browser can reach.
Scene 6 `flow` (4 nodes) kicker "One cycle": nodes [Prove/harmless test], [Patch/fixed version], [Re-scan/NEGATIVE], [Fixed/bug gone]; notes ["NEGATIVE = fixed"]; no back text.
s6a: Every cycle follows the same four steps.
s6b: First, the engine proves the bug with one harmless test.
s6c: Next, the patch upgrades the software to the fixed version.
s6d: Then a re-scan runs again, and it finds nothing.
s6e: The result is called negative, and negative means fixed.
Scene 7 `cards` (grid, 4) kicker "Honest status": [h "Proven" b "Gated run and re-scan"], [h "Scheduled" b "Real CVE, build planned"], [h "Incomplete" b "Proof works, run did not"], [h "No clean CVE" b "Said plainly"].
s7a: The lab is honest about what it has proven.
s7b: Proven means a gated run, plus a patch and a negative re-scan.
s7c: Some cells hold a real bug that is not built yet.
s7d: Others have a working proof, but the engine run did not finish.
s7e: And if no clean CVE exists, the lab says so plainly.
Scene 8 `beforeafter` kicker "Real is not severe": before t "Info leak" lines ["Rated 5.3", "Still real"]; after t "Code run" lines ["Rated 9.8", "Also real"].
s8a: A real bug is not always a severe one.
s8b: A small information leak can score five point three.
s8c: A remote code bug can score nine point eight.
s8d: The lab shows both, and never blurs them.
Scene 9 `cards` (grid, 4) kicker "Why it is safe": [h "Internal" b "No outside network"], [h "No internet" b "Targets stay closed"], [h "No ports" b "Nothing published"], [h "Scope lock" b "One practice copy"].
s9a: Safety comes first, so the lab stays on an internal network only.
s9b: It has no internet access, and it publishes no ports.
s9c: Each practice copy also has a small memory cap.
s9d: Each run is locked to one practice copy and touches nothing else.
s9e: Raw evidence stays on the lab computer, never in the app.
Scene 10 `screen` kicker "Where the AI sits": image `watch-scope.png`, marks `[{"x":27.8,"y":27,"label":"Planner"},{"x":63,"y":28,"label":"Worker"},{"x":79,"y":70,"label":"AI brain"}]`, note "The AI brain is outside the lab".
s10a: In the app, a planner hands each step to a worker.
s10b: The worker acts only inside the lab, on the one practice copy.
s10c: The AI brain sits outside the lab and sees only text.
s10d: So the AI brain can never reach the target.
Scene 11 `beforeafter` kicker "What you see": before t "Hidden" lines ["Payloads", "Host paths"]; after t "Shown" lines ["The bug", "The fix", "The check"].
s11a: A sanitizer hides what could be misused, such as payloads and host paths.
s11b: Learners see the bug, the fix and the check.
s11c: The app refuses any recorded run that looks like code or traffic.
Scene 12 `bigtext` kicker "One real bug": head "Apache Solr", sub "From bug to fixed", tag "Day one proof".
s12a: Now let us follow one real bug, from start to finish.
s12b: It is in Apache Solr, a search platform, the seventh category.
s12c: The lab made this proof on day one of the search category.
Scene 13 `cards` (grid, 4) kicker "The bug": [h "Solr 8.1.1" b "Vulnerable lab copy"], [h "Severity 7.2" b "Out of ten"], [h "Known exploited" b "On the public list"], [h "Fixed in 8.2.0" b "The patched twin"].
s13a: The lab copy ran Solr version 8.1.1, which is vulnerable.
s13b: The bug is rated seven point two out of ten for severity.
s13c: It is on the public known exploited list.
s13d: In plain words, one screen trusted too much of what a visitor sent.
s13e: Solr fixed it in version 8.2.0.
Scene 14 `cards` (grid, 4) kicker "The proof": [h "Real finding" b "Proven in the lab"], [h "Proof gate" b "Passed"], [h "Re-scan" b "NEGATIVE"], [h "Lab only" b "Nothing outside"].
s14a: The proof gate needs a real finding and a negative re-scan.
s14b: The finding came from the engine's own run, not from a person.
s14c: Screens show the result, never how the bug is triggered.
s14d: And nothing outside the lab was touched.
Scene 15 `beforeafter` kicker "The fix": before t "Vulnerable" lines ["Solr 8.1.1", "Real CVE", "Practice copy"]; after t "Fixed" lines ["Solr 8.2.0", "Patched twin", "NEGATIVE"].
s15a: Before the fix, the practice copy ran Solr 8.1.1.
s15b: The harmless test proved the bug there.
s15c: After the fix, the patched twin ran Solr 8.2.0.
s15d: The same test was blocked, so the re-scan was negative.
Scene 16 `cards` (grid, 3) kicker "The numbers": [h "45 s" b "Re-scan time"], [h "0" b "Containers left"], [h "51/51" b "Teaching test passed"].
s16a: The re-scan took only forty five seconds.
s16b: The lab left no containers behind afterwards.
s16c: The app's teaching test passed fifty one out of fifty one checks.
s16d: So the whole cycle was quick and left nothing behind.
Scene 17 `bigtext` kicker "The result": head "NEGATIVE = fixed", sub "The re-scan finds nothing".
s17a: A negative re-scan is good news.
s17b: It means the fix worked.
s17c: You learned the bug, the fix and the check, in order.
s17d: That is how people learn to defend, one real bug at a time.
s17e: The next film shows the app that tells these stories.
If a line has no supporting fact, add a fact (word-for-word quote); if you truly cannot support a line, keep the line and say so in your reply.

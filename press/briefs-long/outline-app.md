
## OUTLINE for this film: "The lab app: a guided tour" (viewer: juniors, reviewers and managers; 4 to 5 minutes; 18 scenes). Use the narration lines EXACTLY (id then text). Scene blocks, kickers and screen data are fixed; you write only the on-screen item text, from the facts.
Scene 1 `bigtext` kicker "The app": head "The lab app", sub "Start, watch, learn", tag "A guided tour".
s1a: This web app turns a hard technical process into something you can watch.
s1b: It shows a safe practice test, step by step, from start to finish.
s1c: It needs a desktop screen, at least twelve eighty by eight hundred pixels.
s1d: Afterwards, you can read the lesson and the evidence.
Scene 2 `screen` kicker "The Runs page": image `runs.png`, marks `[{"x":25.6,"y":17,"label":"Curated cycles"},{"x":36.5,"y":17,"label":"Experiments"},{"x":76,"y":31,"label":"Watch"}]`, note "Open a recorded run".
s2a: The app starts with a list of recorded runs.
s2b: There are 46 of them in the app.
s2c: Twenty seven are curated cycles, one full cycle per product.
s2d: Nineteen are experiments, and your own new runs land there.
s2e: Finished, failed and timed out runs all stay, because failures are lessons.
Scene 3 `screen` kicker "Start a run": image `start.png`, marks `[{"x":74,"y":11,"label":"Step 1 of about 26"},{"x":84,"y":73,"label":"Continue"}]`, note "You pick a practice copy and a goal".
s3a: To start your own run, open the wizard.
s3b: It walks you through about twenty six short steps.
s3c: You pick a practice copy and a learning goal.
s3d: Nothing real is touched, because the targets stay internal.
s3e: A scope lock keeps the run to one practice copy.
Scene 4 `flow` (4 nodes) kicker "After Launch": nodes [Requested/sent], [Running/in lab], [Checking/the fix], [Lesson/ready]; no back text; notes [].
s4a: Press Launch once, because pressing twice made duplicate runs.
s4b: After Launch, a progress strip shows four stages.
s4c: They are Requested, Running, Checking the fix, and Lesson ready.
s4d: Launch once looked silent to people, so this strip was added.
s4e: When it says Lesson ready, the run is finished.
Scene 5 `screen` kicker "Watch the run": image `watch-scope.png`, marks `[{"x":27.8,"y":27,"label":"Planner"},{"x":63,"y":28,"label":"Worker"},{"x":79,"y":70,"label":"AI brain"}]`, note "The map of one run".
s5a: Now watch a run on the map.
s5b: A planner hands each step to a worker in the lab.
s5c: The AI brain sits outside the lab and sees only text.
s5d: It has no direct line to the target.
s5e: The scope lock shows that the run stays on one address.
Scene 6 `flow` (4 nodes) kicker "Five phases": nodes [Scope/one address], [Look/around], [Try/harmless test], [Proof/finding]; notes ["Then: Wrap up"]; no back text.
s6a: Every run follows five phases, in a fixed order.
s6b: In Scope, the agent may touch one address only.
s6c: In Look around, the checks are read only, and nothing is changed.
s6d: In Try it, the engine runs one harmless test.
s6e: In Proof, the answer proves the bug, and the lab records it.
Scene 7 `screen` kicker "The red dot": image `watch-proof.png`, marks `[{"x":49,"y":34,"label":"Bug proven"}]` (ONE mark only), note "Steps, requests and findings count up".
s7a: On the timeline, a red dot marks the proof.
s7b: Click it, and the run jumps to that moment.
s7c: The counters show steps, requests and findings.
s7d: The details stay hidden, and raw files stay on the lab computer.
Scene 8 `screen` kicker "Wrap up": image `watch-wrap.png`, marks `[{"x":43,"y":8,"label":"Wrap up"},{"x":96,"y":8,"label":"Evidence"}]`, note "The planner judges it".
s8a: In Wrap up, the planner judges the run.
s8b: The lab then cleans up, and the practice copy is left as it was.
s8c: The result here reads one finding.
s8d: Press Evidence at the top right to see what the lab proved.
Scene 9 `cards` (grid, 4) kicker "What the lab proved": [h "The bug" b "Real public CVE"], [h "The fix" b "Vulnerable to fixed"], [h "The check" b "NEGATIVE re-scan"], [h "Verified" b "Named in the panel"].
s9a: The Evidence panel opens with a plain lesson.
s9b: It names the real public CVE behind the bug.
s9c: The fix moves the software from a vulnerable version to a fixed version.
s9d: The check is a re-scan of the same practice copy.
s9e: The panel says when a run was independently verified.
Scene 10 `beforeafter` kicker "NEGATIVE is good news": before t "Bug found" lines ["A real finding", "One harmless test", "Bug proven"]; after t "Re-scan" lines ["Fixed copy", "Same test fails", "NEGATIVE"].
s10a: Now the verdict, which says negative.
s10b: Negative sounds bad, but it is the good result.
s10c: After the fix, the same test is tried again, and it fails.
s10d: When the test fails, the bug is gone.
s10e: Some runs say Not recorded, which means not exported, not never fixed.
Scene 11 `screen` kicker "X-ray": image `xray-worker.png`, marks `[{"x":2,"y":13,"label":"X-ray"},{"x":82,"y":19,"label":"Story"},{"x":87,"y":75,"label":"Bug proven"}]`, note "Connections and modules, never code".
s11a: The X-ray follows one step, with no attack text.
s11b: It shows connections and modules, never code.
s11c: Pick a character, such as Worker one, and read its story.
s11d: Every line is a fixed human sentence, and the details stay redacted.
Scene 12 `screen` kicker "Patch day": image `patch.png`, marks `[]`, note "One real fix end to end".
s12a: Patch day follows one real fix, end to end.
s12b: A practice copy of Django 3.2.4 had a real bug, and Django 3.2.5 fixes it.
s12c: The page shows only file names and line counts, never the lines.
s12d: Django's own fix changed two files, with six lines added and two removed.
s12e: A security fix can be this small, and small is easy to review.
Scene 13 `screen` kicker "Quiz cards": image `quiz.png`, marks `[]`, note "Five questions from real evidence".
s13a: Quiz cards ask five short questions about real runs.
s13b: Each one can be answered only by reading the lab's evidence.
s13c: Try first, then press Show the answer.
s13d: There is no score, because the quiz is for you.
Scene 14 `cards` (grid, 3) kicker "Pick your path": [h "Junior" b "Tour, X-ray, quiz"], [h "Reviewer" b "Patch day, X-ray"], [h "Manager" b "Video, Patch day, tour"].
s14a: Five learning pages teach the same lab from different sides.
s14b: A junior starts with the team tour, then the X-ray and the quiz.
s14c: A reviewer reads Patch day and the X-ray.
s14d: A manager watches the short video, then reads Patch day.
Scene 15 `screen` kicker "Team tour": image `tour.png`, marks `[{"x":38,"y":12.7,"label":"Team tour"},{"x":79,"y":32,"label":"57-second video"}]`, note "One recorded run, five phases".
s15a: The team tour follows one recorded run, from start to finish.
s15b: It is a Drupal run, one minute fifty nine seconds long.
s15c: The pictures and the video were taken from the live app.
s15d: A fifty seven second silent video has the words in the picture.
Scene 16 `screen` kicker "The guide": image `guide.png`, marks `[{"x":36,"y":40,"label":"Start here"},{"x":25,"y":62,"label":"The app"},{"x":54,"y":62,"label":"The gallery"}]`, note "Start with the team tour".
s16a: The guide page is the front door.
s16b: It says to start with the team tour.
s16c: The app is the product, with the live arena as its main screen.
s16d: The gallery shows the same run through other lenses, which are style experiments.
Scene 17 `beforeafter` kicker "Good to know": before t "Saved copy" lines ["Recorded run", "Plays offline"]; after t "Evidence" lines ["Names and sizes", "Raw proof private"].
s17a: A saved copy is a recorded run, not a broken app.
s17b: The Offline badge tells you it is a recorded copy.
s17c: Evidence shows only file names and sizes, on purpose.
s17d: Raw proof stays on the lab computer, never in the app.
Scene 18 `bigtext` kicker "Your turn": head "Try it yourself", sub "Pause, find the dot, read".
s18a: Now try it yourself.
s18b: Press Space to pause, and use the arrow keys to step.
s18c: Find the red dot, then press Evidence.
s18d: That is the whole lesson: the bug, the fix and the check.
If a line has no supporting fact, add a fact (word-for-word quote); if you truly cannot support a line, keep the line and say so in your reply.

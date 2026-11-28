# "Done" is a claim, not a fact

- **The agent says "tests pass" — rerun them yourself.** Agents report the last green run, even if it was before the final edit, and often pipe output through `tail`, which hides whether the command actually failed. Done means: the check ran after the last change, and you saw its output.
- **A green test proves nothing until you have seen it go red.** Break the code on purpose (flip a condition, delete a line), run the test, watch it fail, then restore. We found a whole test suite that had been green for days while its real checks never ran.
- **"Behaviour didn't change" is proven by running, not reading.** Run the old tests on the old code and on the new code. Same results, or it changed.
- **"It doesn't exist / it's impossible" gets verified before you act on it.** Two workers told us opposite things on the same day; the option was sitting in a settings menu.
- **Write what "done" means before you start.** Without a list, the agent tends to stop before everything is finished and call it complete. The list is: what must work, which check proves it, what not to touch.

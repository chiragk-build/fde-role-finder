# Running it every Monday

Only after the person said yes to "Want this to run automatically every Monday?". Never set anything up without that yes. Set up one task, never several.

The weekly run reads the same resume, place and preference from `fde-settings.json`, and shows only roles that are not in `fde-seen.json`. Both files sit in the folder the person works in. Make sure both exist before scheduling (Step 1 and Step 8 write them).

## The task text (use it exactly, with the real folder path)

```
This is the scheduled weekly run of the FDE Role Finder. Nobody is at the screen.
Work in this folder: <full path of the person's job-search folder>.
Use the fde-role-finder skill on the resume, place and preference saved in fde-settings.json there.
Show only roles that are not already in fde-seen.json. Ask no questions and do not offer to schedule anything.
Save the report file in that folder, run the remember step, and end with three lines: how many new roles, the top one, and the file name.
```

## Way 1. The Claude desktop app (recommended: private, nothing leaves the computer but the searches)

**If you are running inside the Claude desktop app** and have a tool to create scheduled tasks, create it yourself:
- task id `fde-role-finder-weekly`, title "FDE roles, every Monday", schedule `0 9 * * 1` (Monday 9:00, local time), the task text above as the prompt.
- Then tell the person, in plain words: it runs while the Claude desktop app is open and the computer is awake; if the app is closed at 9:00 on Monday, it runs the next time they open it. The results appear in the app as a new session, and the report file lands in their folder. They can pause or delete it in the app's scheduled tasks list.

**If you are running in Claude Code in a terminal**, you cannot create a desktop task from here. Tell the person:
1. Open the Claude desktop app, go to Code, and open a session in the same job-search folder.
2. Paste: "Create a scheduled task that runs every Monday at 9 AM with this prompt:" followed by the task text above.
3. Approve it when the app asks. That is all.

What it needs: the Claude desktop app installed and signed in, the app open and the computer awake. If the computer sleeps through Monday 9:00, the app runs one catch-up the next time it is awake and open (Settings has a "Keep computer awake" option; closing a laptop lid still sleeps it). The first time it runs, it may stop at a permission question: open that run in the app and choose "always allow", or press "Run now" once right after setting it up to answer those questions. It uses their Claude plan's usage, about the same as one normal run.

## Way 2. A cloud routine (runs even when the computer is off)

Claude Code can run a task on a schedule in Anthropic's cloud (`/schedule` in Claude Code). Tell the person plainly what it needs before they choose it:
- The skill **and the resume** must be in a GitHub repository the routine can read (a private one). The cloud copy cannot see files on their computer.
- Its network access must be opened up to reach job sites (the default cloud setup blocks most websites).
- Results wait as a session in Claude Code on claude.ai; nothing is emailed. "Succeeded" only means it ended; open the run to see whether the searches worked.
- It uses their Claude plan's usage.
If they still want it, walk them through `/schedule` with the task text above, with the folder path replaced by the repository path. Do not create a GitHub repository for them and do not upload their resume anywhere yourself.

## Way 3. Another agent (for example Codex)
If the agent you are running in has its own way to run a task on a schedule, use it with the task text above and tell the person what it needs (computer on, app open, where results appear) from that agent's own help pages. If it has none, say so plainly and offer Way 1 or Way 2. Never set up an operating-system timer or a script that runs on its own.

## Not this
- A schedule that lives only inside this chat (it stops when the chat closes) is not a weekly run. Do not use one.
- Never send the report by email, message or upload unless the person sets that up themselves.

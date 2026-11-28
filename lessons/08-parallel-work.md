# Working in parallel

- **One writer per folder.** Two agents in the same working tree overwrite each other. `git stash` is shared between worktrees; we lost work to it.
- **List which files each agent may touch** before starting parallel work.
- **"Merged" is not "live".** A change on the main branch is not yet in front of users. A request is closed when it is deployed, not when it lands on main.
- **Worktrees cost disk.** Each took about 2.7 GB; 166 of them filled ours. Delete merged ones the same day.

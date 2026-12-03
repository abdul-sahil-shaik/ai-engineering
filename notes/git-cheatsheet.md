# Git Cheat Sheet

| Command | What it does (my words) |
|---|---|
| `git status` | Shows what changed and what's staged |
| `git pull` | Brings all latest changes from GitHub into our local branch |
| `git push` | Pushes all the changes made in our local branch (laptop) into same-named branch in GitHub (origin) |
| `git branch` |Lists all the branches in the repo |
| `git switch` | Switch from one branch to another |
| `git merge` | Merges the latest commits from the branch you mentioned in command into our local branch |
| `git log --oneline` | Shows the album of save points |
| `git add` | Moves the files (new or edited) into phototray (staging) |
| `git commit` | Takes the snapshot of tracked files (save point) |
| `git init` | Makes local folder into a repository |
| `git remote add origin` | Marks the locker's address with nickname origin |
| `git fetch` | Downloads the latest commits from GitHub |
| `git switch -c` | Creates a new branch and moves to it |
| `git branch -c` | Copies the current branch into a new one |
| `git push -u origin <branch>` | Pushes the changes into branch in GitHub (-u remembers origin/branch, so next time just git push) |
| `git remote -v` | Lists all remote repositories connected with local Git project along with their URLs |

## Mistakes I made
- **git log --oneline** is the command for showing the *album of save points*. I accidentally type it as **git --oneline**
- I ran the command **git pull** before clicking *Merge* on **GitHub**.
# Day 17 - Git Branches, Merge, and Pull Requests

## Branch
A separate line of work. `main` stays safe until changes are merged.

| Command | What it does |
|---|---|
| `git branch` | List branches (`*` = current) |
| `git switch -c <name>` | Create a branch and move to it |
| `git switch <name>` | Move to an existing branch |
| `git branch -d <name>` | Delete a merged branch |
| `git push -u origin <name>` | Push a new branch to GitHub |

## Merge
```bash
git switch main
git merge <branch>
```
Switch to the receiving branch first.

## Merge conflict
Happens when two branches change the same line.
1. Open the file and find `<<<<<<<`, `=======`, `>>>>>>>`
2. Keep the correct content and delete the markers
3. `git add <file>` then `git commit`

## Pull request (PR)
A request on GitHub to review and merge a branch into `main`.
1. Push the branch
2. Open a PR on GitHub
3. Review
4. Merge
5. `git switch main` and `git pull`

You can push more commits to a branch while its PR is open; the PR updates automatically.

## Why it matters
In real teams, `main` often deploys automatically, so all changes go through branches and reviewed PRs.

## Practice done
- Created, merged, and deleted a branch locally
- Created and resolved a merge conflict
- First pull request completed on Day 17

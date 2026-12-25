# Tiny Tasks

A small command-line task list for practicing Git. It uses only Python's standard library and stores tasks in `tasks.json` in the current directory.

## Run it

Requires Python 3. Run commands from this folder:

```powershell
python todo.py add "Learn git status"
python todo.py add "Practice branching" --priority high
python todo.py list
python todo.py done 1
python todo.py remove 1
python todo.py clear-done
```

Use `python todo.py --help` to see the available commands.

## Git practice ideas

- Add a feature on a branch, then merge it.
- Change a file on two branches and resolve the merge conflict.
- Rename a command and inspect the diff before committing.
- Make a commit, then undo it with `git revert`.
- After adding a remote, push a branch and open a pull request.

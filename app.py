rajj@Rajj:/mnt/c/Users/rajas/Devops/git-practice$ git pull --no-rebase origin feature
From https://github.com/Rajashekar-rajj/git-practice
 * branch            feature    -> FETCH_HEAD
Auto-merging app.py
CONFLICT (content): Merge conflict in app.py
Automatic merge failed; fix conflicts and then commit the result.
rajj@Rajj:/mnt/c/Users/rajas/Devops/git-practice$ git status
On branch feature
Your branch and 'origin/feature' have diverged,
and have 1 and 1 different commits each, respectively.
  (use "git pull" if you want to integrate the remote branch with yours)

You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   app.py

no changes added to commit (use "git add" and/or "git commit -a")
rajj@Rajj:/mnt/c/Users/rajas/Devops/git-practice$ car app.py
Command 'car' not found, but can be installed with:
sudo apt install ucommon-utils
rajj@Rajj:/mnt/c/Users/rajas/Devops/git-practice$ cat app.py
def welcome():
    print("Welcome to SecureBank with Rajj")

welcome()
print("DevOps deployment ready")
this is the changed version....
second change................
print("I cupdated the file......")

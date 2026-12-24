# DAY 04 – Git, GitHub & CLI Mastery

## TASK 01 – Git History

```bash
git status
git log
git log --oneline
git log --oneline --graph --all
git show HEAD
git diff
git add .
git diff --staged
```

**Answers:**

1. Full git log shows commit hash, author, date and message.
2. Commit hash is a unique ID for every commit.
3. HEAD points to the current branch's latest commit.
4. git diff shows unstaged changes.
5. git diff --staged shows staged changes.

## TASK 02 – Branch and Switch

```bash
git switch -c experiment
git branch
git add .
git commit -m "Add experiment changes"
git switch main
git switch experiment
git switch -c second-branch main
```

**Answers:**

1. git checkout can switch branches and restore files. git switch is mainly for switching branches.
2. Changes disappeared because they belong to the experiment branch.
3. A branch is a lightweight pointer to a commit, not a complete copy.

## TASK 03 – Merge Your Branch

```bash
git switch main
git merge experiment
git log --oneline --graph
git branch -d experiment
git push origin main
```

**Answers:**

1. A clean merge happens when changes do not conflict. Editing the same lines differently can cause a conflict.
2. Fast-forward merge moves the branch pointer forward without creating a merge commit.
3. We delete merged branches to keep the repository clean.

## TASK 04 – Fork and Pull Request

```bash
git clone https://github.com/YOUR_USERNAME/cohort-day04.git
cd cohort-day04
git switch -c add-viren
mkdir intros
New-Item intros/viren.md
git add .
git commit -m "Add Viren introduction"
git push -u origin add-viren
```

**Answers:**

1. Fork is a copy of a repository. Branch is a separate development line.
2. Origin is the default name of the remote repository.
3. A good PR description explains what changed and why.

Create the Pull Request on GitHub.

## TASK 05 – Review Pull Request

1. Open your partner's Pull Request.
2. Click Files changed.
3. Read the code.
4. Add a useful comment.
5. Click Review changes.
6. Approve or Request changes.

**Answers:**

1. Useful comments find bugs and suggest improvements. Unrelated comments are noise.
2. Comment gives feedback, Approve accepts changes, Request changes asks for corrections.
3. Code review helps juniors learn coding standards and find mistakes.

## TASK 06 – Merge Conflict

```bash
git status
git merge partner-branch
git status
```

Resolve the conflict manually by editing the file and removing:

```text
<<<<<<< HEAD
Your changes
=======
Partner changes
>>>>>>> partner-branch
```

Then run:

```bash
git add .
git commit -m "Resolve merge conflict"
git status
```

To abort a merge:

```bash
git merge --abort
```

**Answers:**

1. Git cannot automatically decide which conflicting code is correct.
2. HEAD refers to the current branch. The branch name refers to the incoming branch.
3. git merge --abort cancels the merge.

## TASK 07 – Command-Line Fluency

```bash
pwd
ls
cd foldername
cd ..
find . -name "*.py"
grep -r "def " .
find . -name "*.py" | wc -l
grep -r "print" . | wc -l
ls -la > contents.txt
```

**Answers:**

1. Pipe (|) sends output from one command to another.
2. find searches for files. grep searches for text.
3. > replaces file content. >> appends content.

## TASK 08 – CLI Cheatsheet

```bash
git status
git add .
git commit -m "message"
git push
git pull
git branch
git switch main
git merge experiment
git log --oneline
git diff
git diff --staged
```

**Answers:**

1. Writing my own cheatsheet helps me understand and remember commands.
2. Markdown with headings and short examples is easy to read.
3. Frequently used commands like git status, git add and git commit should be at the top.
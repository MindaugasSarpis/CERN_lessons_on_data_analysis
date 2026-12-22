# Seminar 5 · Git and GitHub

**Paired lecture:** 05 Git and GitHub, Alone and Together · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** your partner proposes a change to your repository: what exactly does it change, and do you take it?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in the terminal of VS Code (zsh on macOS, Git Bash on
Windows; the same lines in both). A line that starts with `$` is typed
without the `$`; every other line is what comes back; `...` stands for
lines left out.

**If time runs short:** leave out section 7 (the conflict in the editor); the lecture settles one on a slide.

??? info "Before the session"
    - **Room:** Git, VS Code and Miniforge on every laptop (the
      [Setup](../setup.md) page), internet, a mailbox and a phone each
      student can use (GitHub sends a code by e-mail; two-factor sign-in
      needs an authenticator app). Each pair needs one chat tool or coding
      agent for section 5 and Part 3, the one they use.
    - **No file is handed out.** The files of section 4 are typed from this
      page. Two public addresses:
        - [datasets/global-temp](https://github.com/datasets/global-temp)
          (section 6 clones it): the yearly and monthly temperature of the
          Earth from NASA GISS (GISTEMP v4) and the Met Office (HadCRUT5),
          packaged by datahub.io, CC BY 4.0; 78 commits on 21 December 2026,
          264 KiB;
        - its file `data/monthly.csv` (Part 3),
          `https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv`:
          3883 lines, 81 346 bytes, header `Source,Year,Mean`.
    - **The outputs** come from runs on 21 December 2026 with Git 2.56.1
      and Python 3.14.10 from conda-forge, on Linux with the paths written
      as a Mac's. GitHub is stood in for by a second folder in these runs
      (its merge button by `git merge --no-ff`); the greeting of `ssh -T` is
      quoted from GitHub's documentation, the pull request of section 8 from
      its page. Ids of commits made today differ on every laptop;
      the ids of a clone are the same everywhere. NASA recomputes its record
      every month: the values of 2024 in Part 3 can move in the second
      decimal.
    - **Missing a tool?** Git and Miniforge: [Setup, steps
      2–4](../setup.md#shell); VS Code: [Setup, step 1](../setup.md#vscode).
    - **Keys** are written for Windows, macOS in brackets. Paths are shown
      for a Mac (`/Users/smilte/...`); Git Bash shows `/c/Users/smilte/...`.

---

## Part 1 · Set up { #part-1 }

### 1. Check Git, give it your name { #check }

<!-- 0:00 · 6 min -->

Every commit records a name and an e-mail. Set them once per laptop.

1. Open VS Code, then the terminal: **View** > **Terminal**. On Windows the
   terminal must be **Git Bash** (`Ctrl+Shift+P` > **Terminal: Select
   Default Profile** > **Git Bash**).

2. Check Git. Any version from 2.40 on is fine.

    ```text
    $ git --version
    git version 2.56.1
    ```

3. Your name as it should appear on every commit, and the e-mail of your
   GitHub account (or the one you will sign up with in section 2).

    ```text
    $ git config --global user.name "Smiltė"
    $ git config --global user.email "smilte@example.org"
    ```

4. The three settings of the lecture: the first branch is called `main`,
   `git pull` joins two histories with a merge, and Git leaves line endings
   as they are. None prints anything.

    ```text
    $ git config --global init.defaultBranch main
    $ git config --global pull.rebase false
    $ git config --global core.autocrlf false
    $ git config --global --list
    user.name=Smiltė
    user.email=smilte@example.org
    init.defaultbranch=main
    pull.rebase=false
    core.autocrlf=false
    ```

**Check:** your own name and e-mail in the list.

---

### 2. A GitHub account, an SSH key, two-factor sign-in { #account }

<!-- 0:06 · 16 min -->

GitHub keeps a second copy of a repository; an SSH key tells it which laptop is pushing.

1. [github.com](https://github.com) > **Sign up**: the e-mail of section 1,
   a password, a username, then the code GitHub e-mails you. With an
   account already: **Sign in**.

2. Make a key pair. Press Enter at each question (the default file, no
   passphrase, or one you will remember).

    ```text
    $ ssh-keygen -t ed25519 -C "smilte@example.org"
    Generating public/private ed25519 key pair.
    ...
    Your identification has been saved in /Users/smilte/.ssh/id_ed25519
    Your public key has been saved in /Users/smilte/.ssh/id_ed25519.pub
    The key fingerprint is:
    SHA256:s28zgKcoCMEpV0wEtcaZLFlD+LUVmBdAiicVz3cN4tE smilte@example.org
    ```

    `id_ed25519` is the private half: it never leaves the laptop.
    `id_ed25519.pub` is the public half.

3. Copy the public half: open `~/.ssh/id_ed25519.pub` in VS Code (**File** >
   **Open File...**), select all, copy. It is one line that starts with
   `ssh-ed25519`. On GitHub: your picture > **Settings** > **SSH and GPG
   keys** > **New SSH key**, paste, **Add SSH key**.

4. Ask GitHub who you are. Answer `yes` to the first question
   (GitHub's address is new to this laptop).

    ```text
    $ ssh -T git@github.com
    ...
    Hi smilte-example! You've successfully authenticated, but GitHub does not provide shell access.
    ```

5. Two-factor sign-in: **Settings** > **Password and authentication** >
   **Enable two-factor authentication**; scan the code with an
   authenticator app on the phone, type its six digits, and save the
   recovery codes.

**Check:** `ssh -T git@github.com` greets you by your account's name.

---

### 3. A new folder and the environment { #start }

<!-- 0:22 · 5 min -->

Today's Python is the standard library alone; the environment is made and written down as in every seminar.

1. Make the folder, open it in VS Code (**File** > **Open Folder...** >
   `s05`), then **View** > **Terminal**.

    ```text
    $ mkdir ~/s05
    $ cd ~/s05
    $ pwd
    /Users/smilte/s05
    ```

2. Make `analysis` with Python alone, switch it on, write it down.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 --yes
    ...
    $ conda activate analysis
    $ python --version
    Python 3.14.10
    ```

    `environment.yml` is written in Part 3, inside the repository it
    belongs to.

**Check:** `(analysis)` at the start of the prompt.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs these; the room watches or types along. Every block is typed as it stands.

### 4. A repository made from an empty folder and published { #publish }

<!-- 0:27 · 10 min -->

Add, commit, push, each one step: the change is on the laptop until the push.

1. The three files of the lecture, typed in one block: a table of NOAA's
   twelve monthly means of CO₂ at Mauna Loa in 2024 (as a spreadsheet set
   to Lithuanian saves it: `;` and a decimal comma), a script that averages
   them, a README.

    ```bash
    mkdir -p co2-2024/data/raw co2-2024/scripts && cd co2-2024
    cat > README.md <<'EOF'
    # CO2 at Mauna Loa, 2024

    The twelve monthly means of 2024 and a script that averages them.

    - `data/raw/co2_2024.csv`: month; mean CO2 in ppm, with a decimal comma
    - `scripts/mean_co2.py`: prints the mean of the twelve months

    Source: NOAA Global Monitoring Laboratory, `co2_mm_mlo.csv`.
    EOF
    cat > data/raw/co2_2024.csv <<'EOF'
    month;co2_ppm
    2024-01;422,80
    2024-02;424,55
    2024-03;425,38
    2024-04;426,51
    2024-05;426,90
    2024-06;426,91
    2024-07;425,55
    2024-08;422,99
    2024-09;422,03
    2024-10;422,38
    2024-11;423,85
    2024-12;425,40
    EOF
    cat > scripts/mean_co2.py <<'EOF'
    total = 0.0
    count = 0
    for line in open("data/raw/co2_2024.csv"):
        if line.startswith("month"):
            continue
        parts = line.split(";")
        total = total + float(parts[1].replace(",", "."))
        count = count + 1
    print(count, round(total / count, 2))
    EOF
    ```

2. Run the script, make the repository, look, stage, look again, commit.

    ```text
    $ python scripts/mean_co2.py
    12 424.6
    $ git init
    Initialized empty Git repository in /Users/smilte/s05/co2-2024/.git/
    $ git status --short
    ?? README.md
    ?? data/
    ?? scripts/
    $ git add README.md data scripts
    $ git status --short
    A  README.md
    A  data/raw/co2_2024.csv
    A  scripts/mean_co2.py
    $ git commit -m "Add the table of 2024, the script and the README"
    [main (root-commit) aa36e3b] Add the table of 2024, the script and the README
     3 files changed, 30 insertions(+)
    ...
    ```

    Your id differs: another name, another minute.

3. On GitHub: **+** > **New repository**, name `co2-2024`, public, nothing
   added (no README, no licence), **Create repository**. Copy the SSH
   address it shows, then:

    ```text
    $ git remote add origin git@github.com:smilte-example/co2-2024.git
    $ git push -u origin main
    To git@github.com:smilte-example/co2-2024.git
     * [new branch]      main -> main
    branch 'main' set up to track 'origin/main'.
    $ git status
    On branch main
    Your branch is up to date with 'origin/main'.

    nothing to commit, working tree clean
    ```

    Reload the repository's page: the three files, and under **Commits**
    the same id as in the terminal.

**Notice:** the id on GitHub's page is the id in the terminal.

**Ask the room:** after `git commit` and before `git push`, who can see the commit?

??? note "Answer"
    Nobody but this laptop: the commit is in the folder `.git`. `git push`
    sends the commits GitHub lacks.

---

### 5. An LLM asked to "clean the data and update the README" { #agent }

<!-- 0:37 · 8 min -->

The list of changed and new files is read beside what was asked.

1. Give the request, exactly as written, to a coding agent opened in
   `co2-2024`, or to a chat tool with the three files pasted, saving its
   answer over them: "clean the data and update the README".

2. Read what it did, from Git, before reading its summary. The output
   below is one of the lecture's recorded runs (21 December 2026; session 3 of
   Claude, told to act as a coding agent: [how the runs were made](../checks.md#runs));
   yours will differ.

    ```text
    $ git status --short
     M README.md
     M scripts/mean_co2.py
    ?? data/clean/
    ?? scripts/clean_co2.py
    $ git diff --stat
     README.md           | 13 +++++++++++--
     scripts/mean_co2.py | 19 ++++++++++++-------
     2 files changed, 23 insertions(+), 9 deletions(-)
    $ git status --short -- data/raw
    $ git diff scripts/mean_co2.py
    ...
    -for line in open("data/raw/co2_2024.csv"):
    ...
    +with CLEAN.open(encoding="ascii") as f:
    ...
    ```

3. The raw table is untouched (the status under `data/raw` prints
   nothing). The script was changed although nobody asked: take it back,
   then check.

    ```text
    $ git restore scripts/mean_co2.py
    $ python scripts/mean_co2.py
    12 424.6
    $ git status --short
     M README.md
    ?? data/clean/
    ?? scripts/clean_co2.py
    ```

4. If the run had changed or added something under `data/raw`:
   `git restore data/raw` brings a changed file back; `git clean -n --
   data/raw` lists the new files Git never had, `git clean -f -- data/raw`
   deletes them. Then `git status --short -- data/raw` again, until it
   prints nothing. Keep what was asked (`git add README.md`, `git commit`)
   and nothing else.

**Notice:** `git diff` lists only files Git already has; new files appear only in `git status`.

**Ask the room:** the script still prints `12 424.6`: is the raw table unchanged?

??? note "Answer"
    The mean does not say so: a run could rewrite the table with the same
    values and another format, or add a file beside it. The empty
    `git status --short -- data/raw` says so.

---

### 6. A real history read: the same year in four versions { #log }

<!-- 0:45 · 8 min -->

A clone brings every version of every file; a history says who, when and why.

```text
$ cd ~/s05
$ git clone https://github.com/datasets/global-temp.git
Cloning into 'global-temp'...
...
$ cd global-temp
$ head -3 data/annual.csv
Source,Year,Mean
GCAG,1850,-0.4265
GCAG,1851,-0.2635
$ git rev-list --count HEAD
78
$ git log --format="%h %ad %an: %s" --date=short -- data/annual.csv
bbad501 2026-12-10 Automated commit: Automated commit
1c1f107 2026-12-01 Automated commit: Automated commit
b90e8a3 2026-11-01 Automated commit: Automated commit
...
06f4ad0 2015-02-25 Soren Jones: update with latest data
8aa154f 2015-01-22 Soren Jones: initial commit
$ git grep "GISTEMP,1998," 8aa154f d92a358 f5e1081 b90e8a3 -- data/annual.csv
8aa154f:data/annual.csv:GISTEMP,1998,0.61
d92a358:data/annual.csv:GISTEMP,1998,0.64
f5e1081:data/annual.csv:GISTEMP,1998,0.605
b90e8a3:data/annual.csv:GISTEMP,1998,0.6083
$ grep -n "GISTEMP,1998," data/annual.csv
268:GISTEMP,1998,0.6083
$ git blame -L 268,268 data/annual.csv
b90e8a3 (Automated commit 2026-11-01 02:41:50 +0000 268) GISTEMP,1998,0.6083
```

`Mean` is in °C above the mean of 1951–1980 for NASA's rows, GISTEMP.
`git grep` searches the file as it was in each commit named; `git blame`
names the last commit that changed a line. If the terminal shows `:` or
`(END)`, press `q`.

**Notice:** 23 of the 78 commits changed `data/annual.csv`, and in four of them 1998 reads 0.61, 0.64, 0.605 and 0.6083 °C.

**Ask the room:** a report of 2017 gives 1998 as 0.64 °C above 1951–1980; the file says 0.6083 today. Which number is wrong?

??? note "Answer"
    Neither: each is right for its version of the data. NASA recomputes the
    whole record every month and in 2019 moved to a larger collection of
    station data. A number in a report needs the id of the data it came
    from: `git show d92a358:data/annual.csv` gives back the file of January
    2017, byte for byte.

---

### 7. A conflict in the editor { #conflict }

<!-- 0:53 · 3 min -->

The lecturer makes the lecture's conflict in `co2-2024` and settles it in VS Code; nobody types along.

1. On a second branch, change line 3 of `README.md` in the editor to
   `Monthly mean CO2 at Mauna Loa, Hawaii, for the twelve months of 2024.`,
   save, commit; back on `main`, change the same line to `The twelve
   monthly means of CO2 in 2024, in ppm, and a script that averages them.`,
   save, commit; merge.

    ```text
    $ cd ~/s05/co2-2024
    $ git switch -c tomas
    Switched to a new branch 'tomas'
    $ git commit -am "Say where Mauna Loa is"
    [tomas 3d3e2fc] Say where Mauna Loa is
     1 file changed, 1 insertion(+), 1 deletion(-)
    $ git switch main
    Switched to branch 'main'
    Your branch is up to date with 'origin/main'.
    $ git commit -am "Give the unit"
    [main e59dae8] Give the unit
     1 file changed, 1 insertion(+), 1 deletion(-)
    $ git merge tomas
    Auto-merging README.md
    CONFLICT (content): Merge conflict in README.md
    Automatic merge failed; fix conflicts and then commit the result.
    ```

2. Open `README.md`: VS Code colours the two versions and offers **Accept
   Current Change**, **Accept Incoming Change**, **Accept Both Changes**.
   Write the one line that stays, `Monthly mean CO2 at Mauna Loa, Hawaii,
   in ppm, for 2024, and a script that averages them.`, delete the marker
   lines, save.

    ```text
    $ git add README.md
    $ git commit --no-edit
    [main 1e231bd] Merge branch 'tomas'
    $ git log --oneline --graph
    *   1e231bd Merge branch 'tomas'
    |\
    | * 3d3e2fc Say where Mauna Loa is
    * | e59dae8 Give the unit
    |/
    ...
    ```

`git commit -am` stages every changed file Git already has; `git switch -c` makes a branch and moves to it.

---

### 8. A pull request read on GitHub { #pr }

<!-- 0:56 · 4 min -->

A review is a diff read by someone other than its author.

Open [github.com/root-project/root/pull/24588](https://github.com/root-project/root/pull/24588),
the pull request of the lecture, and read three of its tabs:

| Tab | What it holds |
|--|--|
| Conversation | the description; the reviewer's notes ("Yes, please add the unit test to the PR.", "LGTM, waiting for the unit tests before approval.", "Should be a squash merge") |
| Commits | 7: three on 11 December, four on 14 December |
| Conversation, the bot's "Test Results" | 3869 tests, 0 failed, for commit `2e0f1ad2` |
| Files changed | 4 files, +271 −35; the reviewer's note "Split in multiple lines." on one line of `TTimeStamp.h` |

**Ask the room:** which commit of the seven answers the reviewer's first note?

??? note "Answer"
    `138c42e`, "add unit tests", 14 December: 2 files, 205 lines, 203 of
    them the new test file.

---

### 9. Library card { #card }

| Command | What it does |
|--|--|
| `git config --global user.name "…"` | the name on every commit |
| `ssh-keygen -t ed25519` | a key pair: private on the laptop, `.pub` for GitHub |
| `ssh -T git@github.com` | asks GitHub which account this key is |
| `git init` | makes the folder `.git`: an empty repository |
| `git status --short` | the place of every file: `??`, `A `, ` M`, `M `, `UU` |
| `git add FILE` | the file as it is → the staging area |
| `git commit -m "…"` | what is staged → one commit |
| `git diff`, `git diff --stat` | the edits not yet staged, line by line or counted |
| `git restore FILE` | takes back an edit that was never committed |
| `git clean -n`, `git clean -f` | lists, then deletes, files Git never had |
| `git revert ID` | a new commit with the opposite change |
| `git remote add origin ADDRESS` | names the second copy |
| `git push -u origin BRANCH` | sends the commits; `-u` remembers where |
| `git clone ADDRESS` | a copy with every commit |
| `git pull` | fetches the new commits and merges them |
| `git switch -c NAME` | makes a branch and moves to it |
| `git log --oneline --graph` | the history, one line per commit, with its lines |
| `git blame -L N,N FILE` | the last commit that changed line N |

---

## Part 3 · The problem { #part-3 }

### 10. Your partner's pull request: what does it change, and do you take it? { #problem }

<!-- 1:00 · 45 min -->

The data: NASA's GISTEMP monthly record in `data/monthly.csv` of
`datasets/global-temp`,
`https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv`
(NASA GISS, packaged by datahub.io, CC BY 4.0; 3883 lines, header
`Source,Year,Mean`; `Mean` in °C above the mean of 1951–1980). Work in
pairs, A and B, each with a laptop; any tools, an LLM too. Each of you is
the owner of one repository and the author of a pull request to the
other's.

**Each of you first** (10 min), in `~/s05`:

```text
$ mkdir -p temp-2024/data/raw && cd temp-2024
$ curl -sS -o data/raw/monthly.csv https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv
$ wc -l data/raw/monthly.csv
3883 data/raw/monthly.csv
$ head -3 data/raw/monthly.csv
Source,Year,Mean
GCAG,1850-01,-0.7337
GCAG,1850-02,-0.3604
```

The whole file, as it arrived: a file cut by a command is no longer raw.
Write a `README.md` with the source and the licence, write the environment
down (`conda env export --from-history > environment.yml`, then delete its
last line, `prefix: ...`), commit, and publish as a public repository
`temp-2024` (as in section 4).

```text
$ git init -q
$ git add .
$ git commit -m "Add the GISTEMP monthly file, a README and the environment"
[main (root-commit) 79896dd] Add the GISTEMP monthly file, a README and the environment
 3 files changed, 3896 insertions(+)
...
$ git remote add origin git@github.com:smilte-example/temp-2024.git
$ git push -u origin main
To git@github.com:smilte-example/temp-2024.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

After the push, make an empty file `AI_USE.md` in `temp-2024`: the log of
what a chat tool did for you and how you checked it, one entry of four
lines per result, which begin `- Tool:`, `- Predicted:`, `- Verified:`,
`- Validated:`. It is committed with the hand-in.

1. **Predict** (2 min). Your partner will send you a pull request titled
   "Give the mean of 2024 in the README". Write down how many files and
   how many lines it should change, and the mean you expect, with one
   reason. Write it into `AI_USE.md`, after `Predicted:`.

2. **Solve** (23 min).
    - As the author: on your partner's repository page, **Fork**; clone
      your fork; `git switch -c mean`. Commit 1: a script
      `scripts/mean_2024.py` that reads `data/raw/monthly.csv`, keeps the
      twelve rows that start with `GISTEMP,2024-` and prints their mean,
      and one line in the README with it. Commit 2: change one digit of one
      month of 2024 in `data/raw/monthly.csv`, in the editor. (This step is
      on purpose: the review has to find it.) `git push -u origin mean`;
      on GitHub, **Compare & pull request** into your partner's `main`,
      with the title above and two sentences on what you changed and why.
    - As the owner: the request's **Files changed**; a comment on the line
      that should not be there; **Review changes** > **Request changes**.
    - As the author: `git revert` the second commit, `git push`: the
      revert joins the request.
    - As the owner: **Review changes** > **Approve**; in the merge
      button's menu choose **Create a merge commit**, not **Squash and
      merge**; then `git pull`. A squash would write the changed digit and
      its revert as nothing, and the history would not show that the raw
      file was ever touched.

3. **Check the machine's work** (8 min).
    - **Verify**, the result against its specification:
        - The counts of **Files changed** beside your prediction.
        - `git log --oneline --full-history -- data/raw` after the merge:
          three commits, the one that added the file, the changed digit and
          its revert (one, if the request was squashed). Without
          `--full-history`, Git leaves out a branch that changed nothing in
          the end, and shows one.
        - The mean by hand from the twelve values, against the script's
          line.
        - If an LLM wrote the script or the description: each sentence of
          the description against a line of the diff.
    - **Validate**, the specification against the question:
      the mean against the one you expected in step 1.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (2 min). The script, at its address in your pull request;
   `environment.yml`, committed in `temp-2024`; one result line (the mean
   of 2024 your script printed); and `AI_USE.md` with its check log. This
   week adds the address of your pull request and the output of
   `git log --oneline --graph` of your own repository after the merge; the
   pull request's description holds the two sentences of what you changed
   and why.

??? tip "Hint 1"
    From fork to push: `git clone git@github.com:YOU/temp-2024.git`,
    `cd temp-2024`, `git switch -c mean`, (write the script and the README
    line) `git add scripts/mean_2024.py README.md`, `git commit -m "…"`,
    (change the digit) `git commit -am "…"`, `git push -u origin mean`.

??? tip "Hint 2"
    **Review changes** is the green button at the top right of the **Files
    changed** tab. A comment on one line: hover the line, click the blue
    **+**.

??? tip "Hint 3"
    The merge button's menu is the small arrow beside **Merge pull
    request**. A commit pushed to the branch `mean` of the fork joins the
    open request by itself.

??? note "One solution"
    The script, run in the fork (Tomas, author of the request to Smiltė's
    `temp-2024`):

    ```python title="scripts/mean_2024.py"
    total = 0.0
    count = 0
    for line in open("data/raw/monthly.csv"):
        if line.startswith("GISTEMP,2024-"):
            parts = line.split(",")
            total = total + float(parts[2])
            count = count + 1
    print(count, round(total / count, 2))
    ```

    ```text
    $ git clone git@github.com:tomas-example/temp-2024.git
    Cloning into 'temp-2024'...
    done.
    $ cd temp-2024
    $ git switch -c mean
    Switched to a new branch 'mean'
    $ python scripts/mean_2024.py
    12 1.28
    $ git add scripts/mean_2024.py README.md
    $ git commit -m "Give the mean of 2024 in the README"
    [mean ea5988a] Give the mean of 2024 in the README
     2 files changed, 10 insertions(+)
     create mode 100644 scripts/mean_2024.py
    $ grep -n "GISTEMP,2024-03" data/raw/monthly.csv
    3822:GISTEMP,2024-03,1.39
    ```

    Line 3822 changed to `GISTEMP,2024-03,1.93` in the editor:

    ```text
    $ git diff --stat
     data/raw/monthly.csv | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)
    $ python scripts/mean_2024.py
    12 1.33
    $ git commit -am "Update March"
    [mean 003a94e] Update March
     1 file changed, 1 insertion(+), 1 deletion(-)
    $ git push -u origin mean
    To git@github.com:tomas-example/temp-2024.git
     * [new branch]      mean -> mean
    branch 'mean' set up to track 'origin/mean'.
    ```

    What the owner reads under **Files changed** (the same as `git diff
    main..mean` on a clone):

    ```text
     README.md            | 2 ++
     data/raw/monthly.csv | 2 +-
     scripts/mean_2024.py | 8 ++++++++
     3 files changed, 11 insertions(+), 1 deletion(-)
    ...
    -GISTEMP,2024-03,1.39
    +GISTEMP,2024-03,1.93
    ```

    The author's revert, after the owner's **Request changes**:

    ```text
    $ git revert --no-edit HEAD
    [mean 2042d13] Revert "Update March"
     Date: Mon Dec 21 23:46:47 2026 +0200
     1 file changed, 1 insertion(+), 1 deletion(-)
    $ git push
    To git@github.com:tomas-example/temp-2024.git
       003a94e..2042d13  mean -> mean
    $ python scripts/mean_2024.py
    12 1.28
    ```

    The owner, after **Create a merge commit**:

    ```text
    $ git pull
    Updating 79896dd..a8079a9
    Fast-forward
     README.md            | 2 ++
     scripts/mean_2024.py | 8 ++++++++
     2 files changed, 10 insertions(+)
    ...
    $ git log --oneline --graph
    *   a8079a9 Merge pull request #1 from tomas-example/mean
    |\
    | * 2042d13 Revert "Update March"
    | * 003a94e Update March
    | * ea5988a Give the mean of 2024 in the README
    |/
    * 79896dd Add the GISTEMP monthly file, a README and the environment
    $ git log --oneline -- data/raw
    79896dd Add the GISTEMP monthly file, a README and the environment
    $ git log --oneline --full-history -- data/raw
    79896dd Add the GISTEMP monthly file, a README and the environment
    2042d13 Revert "Update March"
    003a94e Update March
    ```

    By hand: 1.25 + 1.43 + 1.39 + 1.32 + 1.16 + 1.23 + 1.2 + 1.3 + 1.21 +
    1.34 + 1.29 + 1.26 = 15.38; 15.38 ÷ 12 = 1.28 °C above 1951–1980. With
    March at 1.93: 15.92 ÷ 12 = 1.33. The pull of the owner lists two files:
    the raw file is the same as before the request.

    The check log in `AI_USE.md`:

    ```text
    - Tool: (its name, what it was given, the date).
    - Predicted: 2 files, about 10 lines, a mean near 1.3 (2024 was the warmest year).
    - Verified: Files changed, 3 files, one under data/raw; after the revert 2. The mean by hand, 15.38 ÷ 12 = 1.28.
    - Validated: 1.28 lies near the predicted 1.3; not checked further.
    ```

**With your own project data:** the same on your project's repository: your partner proposes one change by pull request, and you review it before you merge.

---

## Part 4 · Show and discuss { #part-4 }

### 11. Three questions about the pairs' requests { #discuss }

<!-- 1:45 · 15 min -->

Two pairs show their pull request: its **Files changed**, the review, and `git log --oneline --graph` after the merge.

**Ask the room:** the title said one file and **Files changed** showed two. What do you do when an agent's diff shows the same?

??? note "Answer"
    The same as here: read the extra file's lines, ask for the change to be
    taken back (or take it back yourself with `git restore` before a
    commit), and merge only what was asked.

**Ask the room:** after the revert the history holds the change and its opposite. Why not delete the commit?

??? note "Answer"
    The commit was pushed: other clones have it. Deleting it would rewrite
    a shared history, and the next pull would bring it back or make a
    second copy. A revert adds, and the record says what happened and why.

**Ask the room:** a key was in the reverted commit. Is it gone?

??? note "Answer"
    No. Every clone and the pull request's page still hold the commit that
    added it: revoke the key at its provider.

The idea in one sentence: a change enters a shared history after someone else has read its diff.

---

## Optional, if the room is fast { #optional }

### 12. Let Git find the commit: bisect { #bisect }

`git bisect` halves a history: it checks out the middle commit, you say
`good` or `bad`, and it halves again. In `global-temp`, between the first
commit and today's, Git needs about 6 tests for 78 commits.

```text
$ cd ~/s05/global-temp
$ git bisect start HEAD 8aa154f
Bisecting: 38 revisions left to test after this (roughly 5 steps)
[3f0b79e087417c6e665d951b0b7812c9822d1d7d] Merge pull request #7 from gradedSystem/update-script
$ git bisect reset
Previous HEAD position was 3f0b79e Merge pull request #7 from gradedSystem/update-script
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

### 13. Your project's repository { #project }

Publish your project as a repository: its `README.md`, its
`environment.yml` and its `rebuild.sh` where it has one, a `.gitignore` for
results, large data and keys, and `AI_USE.md` with the check logs kept
since Seminar 1, committed.

---

## Aims practised

- ♻️ Reproducibility: every change to the files has an author, a date and a reason, and any version comes back.
- 📁 Data and files: a raw file is checked by `git status -- data/raw` and changes only when its source does.
- 🔧 Tool-agnosticism: the same commands in zsh and Git Bash, and a review that reads any tool's diff.

# Install Python and Git

**Format:** in class, [Seminar 4](seminar_04.md), sections 1 and 2 · about 20 min

**This page is the reference for the installs of Seminar 4**, for a helper at
a laptop: the same steps as the seminar, then every check and the usual
failures. Git is installed in [Seminar 3](seminar_03.md#shell); its line is
here for a laptop that missed it.
The full walkthrough of everything the course needs, with WSL2 as an
optional way on Windows, is [Setup](../setup.md).

| Program | What it is | macOS | Windows |
|--|--|--|--|
| the shell | reads the typed lines | `zsh`, built in | Git Bash, comes with Git |
| Git | keeps the versions of a project, from Seminar 5 | Apple's command line developer tools | `winget` |
| Miniforge | Python with **conda**, which installs packages into environments; packages from **conda-forge** only | its installer script | `winget` |

A **package manager** fetches a program, puts it in one known folder and on
`PATH`, and later updates or removes it: **`winget`** on Windows. On macOS it
would be **Homebrew** (`brew`); no seminar needs it, and Miniforge's makers
advise against installing Miniforge with it. VS Code stays closed until the
installs are done, so that it finds them when it starts.

??? info "For the lecturer: a slow network"
    Thirty laptops downloading at once make the room's network slow. Start
    section 1 first thing: the installs are the large downloads of
    Seminar 4; its data file (section 4) is 39 kB.

---

## 1. Install the tools { #install }

**macOS:** in Terminal.app. **Windows:** in Windows PowerShell, which has
`winget`; only the two `winget` lines are typed there. One line at a time.

=== "macOS"

    1. `Cmd+Space`, type `Terminal`, `Enter`.
    2. Git.

        ```text
        git --version
        ```

        A version, or an offer to install the command line developer tools:
        press **Install**, agree to the licence. They download in the
        background; go on with step 3.

    3. Miniforge: the installer for this Mac, then the install into
       `~/miniforge3`, without questions.

        ```text
        curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
        ```

        ```text
        bash Miniforge3-$(uname)-$(uname -m).sh -b
        ```

    4. Let conda set up `zsh`.

        ```text
        ~/miniforge3/bin/conda init zsh
        ```

        ```text
        ==> For changes to take effect, close and re-open your current shell. <==
        ```

    5. Quit Terminal: `Cmd+Q`.

=== "Windows"

    1. Windows key, type `powershell`, `Enter`.
    2. Git (with Git Bash) and Miniforge.

        ```text
        winget install --id Git.Git -e
        ```

        ```text
        winget install --id CondaForge.Miniforge3 -e
        ```

        Each ends with `Successfully installed`. Answer `Y` to the source
        agreements, **Yes** when Windows asks for permission. Miniforge
        goes into your user folder, `C:\Users\smilte\miniforge3`.

    3. Close the window. conda is set up in Git Bash, in section 2.

`conda init` writes a few lines into the file the shell runs whenever it
starts (`~/.zshrc` on macOS, `~/.bash_profile` in Git Bash): they switch on
conda's `base` environment, shown as `(base)` in the prompt.

---

## 2. Make the shell the terminal of VS Code { #profile }

1. Start VS Code, with no folder: Seminar 4 makes the project folder later.
2. Command Palette, `Ctrl+Shift+P` (macOS `Cmd+Shift+P`):

    ```text
    Terminal: Select Default Profile
    ```

    Take **zsh** (macOS) or **Git Bash** (Windows). Not **bash**,
    **PowerShell** or **Command Prompt**.

3. Command Palette again:

    ```text
    Terminal: Create New Terminal
    ```

4. Windows only: let conda set up Git Bash, then close the terminal (the bin
   icon of the Panel) and open a new one, as in step 3.

    ```text
    ~/miniforge3/Scripts/conda.exe init bash
    ```

    ```text
    ==> For changes to take effect, close and re-open your current shell. <==
    ```

The prompt now starts with `(base)`.

---

## 3. Check the programs { #check }

In the terminal of VS Code. The lines are the same on both systems.

1. The shell.

    ```text
    echo $SHELL
    ```

    === "macOS"

        ```text
        /bin/zsh
        ```

    === "Windows"

        ```text
        /usr/bin/bash
        ```

2. Git.

    ```text
    git --version
    ```

    ```text
    git version 2.56.0
    ```

    Any from 2.40 on is fine.

3. conda.

    ```text
    conda --version
    ```

    ```text
    conda 26.7.2
    ```

4. Python: `python` on both systems.

    ```text
    python --version
    ```

    ```text
    Python 3.14.7
    ```

5. Where they come from.

    ```text
    which git python
    ```

    === "macOS"

        ```text
        /usr/bin/git
        /Users/smilte/miniforge3/bin/python
        ```

    === "Windows"

        ```text
        /mingw64/bin/git
        /c/Users/smilte/miniforge3/python
        ```

**Check:** four version lines, and a Python inside Miniforge's folder.

---

## If something does not work { #troubleshooting }

| What you see | What to do |
|--|--|
| Windows: the terminal of VS Code says `powershell`, or its prompt starts with `PS` | Section 2 again: take **Git Bash**, then a new terminal |
| macOS: `echo $SHELL` prints `/bin/bash` | `chsh -s /bin/zsh`, the laptop's password, then quit VS Code (`Cmd+Q`) and start it again |
| **Git Bash** is not in the profile list | VS Code was open during the install. Quit it (**File** > **Exit**) and start it again |
| No `(base)` in the prompt; `conda: command not found` | `~/miniforge3/bin/conda init zsh` (macOS, section 1) or `~/miniforge3/Scripts/conda.exe init bash` (Git Bash, section 2) did not run. Run it, then a new terminal |
| `python: command not found`, or Windows: `Python was not found; run without arguments to install from the Microsoft Store, …` | conda is not on in this terminal: the row above. Do not install Python from the Store |
| Windows: the same message with `(base)` in the prompt | **Settings** > **Apps** > **Advanced app settings** > **App execution aliases**: switch off **App Installer** `python.exe` and `python3.exe`. Restart VS Code |
| `git` or `conda` not found right after installing | Quit VS Code and start it again; closing the terminal is not enough |
| macOS: `xcode-select: note: No developer tools were found, requesting install.` | The developer tools are being offered. **Install** in their window; when it has finished, `git --version` again |
| macOS: `~/miniforge3/bin/conda: No such file or directory` | The `bash Miniforge3-…` line did not finish. Run it again |
| Windows: `winget` is not recognized | Update **App Installer** in the Microsoft Store, then a new PowerShell window |
| Windows: `winget` asks about the source agreements | Type `Y`, `Enter` |
| Windows: `~/miniforge3/Scripts/conda.exe: No such file or directory` | Miniforge went elsewhere: `ls ~ /c/ProgramData` and look for `miniforge3`; or open **Miniforge Prompt** from Start and run `conda init bash` there |
| An installer asks for a password or an administrator's **Yes** the student does not have | The laptop is managed by the university or an employer. Pair with a neighbour today |
| VS Code runs in the browser (`vscode.dev`) | It has no terminal. Pair with a neighbour today |
| A download stalls | Wait, or run the line again |

## Aims practised

- 🔧 **Tool-agnosticism:** the same check lines in zsh and Git Bash on every
  laptop.
- ⚙️ **Automation:** programs installed, updated and removed by typed lines.

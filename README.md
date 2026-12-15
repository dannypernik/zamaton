# Making SAT Worksheets

This tool turns the SAT question bank into printable PDF worksheets, each with a matching answer key. You type one short command and the PDFs appear in a folder.

You'll type a few short commands into a text window. Follow the section for your computer: [Mac instructions](#mac-instructions) or [PC instructions](#pc-instructions). Do the one-time setup once (it includes downloading the questions, which needs internet), then do the "each time" steps whenever you want to make worksheets.

---

## Mac instructions

### One-time setup

1. **Check if Python is installed.** Open Terminal (press `Cmd + Space`, type "Terminal", press Enter), then run:

   ```bash
   python3 --version
   ```

   If it shows a version number, such as `Python 3.12.4`, Python is installed: skip step 2. If it says `command not found` or offers to install developer tools, do step 2.
2. **Install Python** (only if step 1 didn't show a version). Download it from python.org and run the installer. Then close Terminal and open it again.
3. **Go to the folder.** Replace the path with wherever the zamaton folder is. (Tip: type `cd ` with a space after it, then drag the folder onto the Terminal window.)

   ```bash
   cd ~/code/zamaton
   ```

4. **Install the tools it needs** (takes a few minutes). Paste these one at a time, pressing Enter after each:

   ```bash
   python3 -m venv venv
   ```

   ```bash
   venv/bin/pip install playwright requests pypdf
   ```

   ```bash
   venv/bin/playwright install chromium
   ```

5. **Download the questions** (takes several minutes; this makes the question files the worksheets are built from). Paste these one at a time:

   ```bash
   venv/bin/python get_questions.py --section math
   ```

   ```bash
   venv/bin/python get_questions.py --section rw
   ```

### Each time you make worksheets

1. Open Terminal and go to the folder (the same `cd` line as above):

   ```bash
   cd ~/code/zamaton
   ```

2. Turn the tools on:

   ```bash
   source venv/bin/activate
   ```

   You'll see `(venv)` at the start of the line. Now go to [Making worksheets](#making-worksheets).

---

## PC instructions

### One-time setup

1. **Check if Python is installed.** Open Command Prompt (press the Windows key, type "cmd", press Enter), then run:

   ```bat
   python --version
   ```

   If it shows a version number, such as `Python 3.12.4`, Python is installed: skip step 2. If it says `'python' is not recognized` or opens the Microsoft Store, do step 2.
2. **Install Python** (only if step 1 didn't show a version). Download it from python.org and run the installer. On the first installer screen, **tick "Add python.exe to PATH"** before clicking Install. Then close Command Prompt and open it again.
3. **Go to the folder.** Replace the path with wherever the zamaton folder is. (Tip: type `cd ` with a space after it, then drag the folder onto the Command Prompt window.)

   ```bat
   cd %USERPROFILE%\Documents\zamaton
   ```

4. **Install the tools it needs** (takes a few minutes). Paste these one at a time, pressing Enter after each:

   ```bat
   python -m venv venv
   ```

   ```bat
   venv\Scripts\pip install playwright requests pypdf
   ```

   ```bat
   venv\Scripts\playwright install chromium
   ```

5. **Download the questions** (takes several minutes; this makes the question files the worksheets are built from). Paste these one at a time:

   ```bat
   venv\Scripts\python get_questions.py --section math
   ```

   ```bat
   venv\Scripts\python get_questions.py --section rw
   ```

### Each time you make worksheets

1. Open Command Prompt and go to the folder (the same `cd` line as above):

   ```bat
   cd %USERPROFILE%\Documents\zamaton
   ```

2. Turn the tools on:

   ```bat
   venv\Scripts\activate
   ```

   You'll see `(venv)` at the start of the line. Now go to [Making worksheets](#making-worksheets).

---

## Making worksheets

These commands are the same on Mac and PC. Do the "each time" steps for your computer first, so `(venv)` shows at the start of the line.

### All Math worksheets

```
python generate.py math
```

Makes one worksheet per topic and difficulty (for example, "Linear Functions 1, 2, 3"), plus an answer key for each. They appear in the `math-worksheets` folder. The keys are inside `math-worksheets/_Answers`.

### All Reading & Writing worksheets

```
python generate.py rw
```

Same idea. The PDFs appear in `rw-worksheets`.

### Just one topic

Add `--skill` and the topic name in quotes:

```
python generate.py math --skill "Linear Functions"
python generate.py rw --skill "Transitions"
```

The name must match exactly (capital letters don't matter). The topics are:

**Math:** Area and Volume · Circles · Distributions · Equivalent Expressions · Linear Equations in One Variable · Linear Equations in Two Variables · Linear Functions · Linear Inequalities · Lines, Angles, and Triangles · Models and Scatterplots · Nonlinear Equations and Systems · Nonlinear Functions · Observational Studies and Experiments · Percentages · Probability · Ratios, Rates, Proportions, and Units · Right Triangles and Trigonometry · Sample Statistics and Margin of Error · Systems of Linear Equations

**Reading & Writing:** Boundaries · Central Ideas and Details · Command of Evidence · Cross-Text Connections · Form, Structure, and Sense · Inferences · Rhetorical Synthesis · Text Structure and Purpose · Transitions · Words in Context

### Only the newest questions

```
python generate.py new-questions
```

Makes a worksheet for each date new questions were added. To pick one date or month:

```
python generate.py new-questions --date 8/8/25
python generate.py new-questions --date 8/2025
```

PDFs go in the `date-added` folder.

### Practice tests

```
python generate.py practice-tests
python generate.py practice-tests --tests SAT4,PSAT1
```

The second line makes only the tests you name. PDFs go in `practice-tests`.

### Everything in one big PDF

```
python generate.py all
```

One combined worksheet and key for Math and one for Reading & Writing, in the `_All` folders inside `math-worksheets` and `rw-worksheets`.

---

## Good to know

- **It takes a while.** A full run can take several minutes. You'll see progress lines scroll by. When the prompt comes back, it's done.
- **Answer keys end in `~Key.pdf`.** Keep them away from students.
- **Only want the keys?** Add `--keys-only` to any command.
- **Choose where the PDFs go** with `--out "some/folder"` (for `math`, `rw` and `practice-tests`).
- **Running it again** replaces older PDFs with the same name.
- **To pick up questions College Board has added since you downloaded**, run `python get_questions.py --section math --resume` and the same with `--section rw`. Only the new ones are downloaded.
- **Practice tests and the SLT worksheets** also save an extra copy in a `Projects/Open Path/...` folder inside your user folder. That's set up for Danny's own filing, so you can ignore it or delete it.

## If something goes wrong

| What you see | What to do |
|---|---|
| `No such file or directory` | You're not in the right folder. Run the `cd` line again. |
| `No module named playwright` (or `requests`, `pypdf`) | The tools aren't turned on. Do the "each time" steps for your computer. If it still happens, redo the one-time setup. |
| `'python' is not recognized` (PC) | Python isn't installed, or "Add python.exe to PATH" wasn't ticked. Reinstall it and tick that box. |
| `no such file or directory: venv/bin/activate` (Mac) or `The system cannot find the path specified` (PC) | The one-time setup wasn't finished, or you're in the wrong folder. Run the `cd` line, then redo the setup. |
| A topic returns nothing | Check the spelling against the topic list above. |
| Messages like `No data or image found for…` | A few questions were skipped. The rest of the worksheet still works. Tell Danny which IDs were listed. |
| Anything else | Copy the last few lines from the window and send them to Danny. |

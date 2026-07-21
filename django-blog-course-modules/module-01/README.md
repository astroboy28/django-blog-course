# Module 01 — September 2 (3 hours)

**Part of:** Client-Server, HTTP, Environment Setup

[⬅ Back to course overview](../README.md)

---

## Session 1 · September 2 (3 hours)

### Part A: What even IS a website? (45 minutes — no computer yet, just talking and drawing)

🔍 **WHAT THIS MEANS: Client and Server**

Imagine you're at a restaurant.
- **You** (sitting at the table) = the **client**. You don't cook the food yourself — you just ask for it.
- **The kitchen** = the **server**. It receives your order, does the work, and sends back a plate of food.
- **The waiter walking back and forth** = the **network** (the internet).

When you type `google.com` into your browser and hit Enter, your browser (the client) sends a **request** ("please give me the Google homepage") across the internet to a computer somewhere else (the server). That server computer processes the request and sends back a **response** — which, in this case, is a web page made of HTML.

Every single website you've ever visited works this way: **request → server does work → response.**

🔍 **WHAT THIS MEANS: HTTP**

HTTP stands for **HyperText Transfer Protocol**. Think of "protocol" as "an agreed set of rules for how the conversation goes," like how a restaurant waiter always writes down your order in a specific format so the kitchen understands it. HTTP is the "language" that browsers (clients) and web servers speak to each other.

An HTTP request always has a **method** describing what the client wants to do:
- **GET** — "please give me a page" (this is what happens every time you click a link)
- **POST** — "here is some data I'm submitting" (this is what happens when you fill out a form and click Submit, like logging in)

An HTTP response always has a **status code** — a 3-digit number telling the client what happened:
- **200** = "OK, here's what you asked for"
- **404** = "I couldn't find that page" (you've seen this before!)
- **302** = "That's not here anymore, go look over there instead" (a redirect)
- **500** = "Something broke on my end" (a server error, meaning the code has a bug)

**In-class activity:** Everyone opens their browser's DevTools (right-click a webpage → "Inspect" → click the "Network" tab), reloads a real website, and finds one real GET request and its 200 status code. We do this together as a class so everyone sees it live.

🔍 **WHAT THIS MEANS: Where does Django fit in?**

Django is a **framework** — a big pre-written toolkit of Python code that handles the boring, repetitive parts of building a website (talking to the database, generating HTML, handling web addresses) so you can focus on writing the parts specific to *your* website (a blog, in our case). Django is the code that runs on the **server** side — it receives the HTTP request and decides what HTTP response to send back.

By the end of today, you will have Django running on your own computer, acting as a tiny practice "server."

---

### Part B: Installing everything (90 minutes, hands-on, step by step)

Before class, you should already have downloaded and installed, and created accounts for:
1. **Python 3.12 or higher** from python.org (during installation, on Windows, make sure to check the box "Add Python to PATH" — this is the #1 setup mistake beginners make)
2. **PostgreSQL 16** from postgresql.org (we'll use this starting Session 4 — installing it now saves time later)
3. **VS Code** (a free code editor) from code.visualstudio.com — **this is the only editor we will use for the entire course**, for every file, every command, and all our version control
4. **Git** from git-scm.com (the actual version-control program running behind the scenes — VS Code gives us a friendly face for it, but Git itself has to be installed separately first)
5. **A free GitHub account** — go to github.com and sign up if you don't already have one. Write down your username; you'll need it constantly. **GitHub is where our project will permanently live, from today's very first commit through the final presentation.**

🔍 **WHAT THIS MEANS: VS Code, the terminal, and Git — how they fit together**

These are three different tools working together, and it's worth knowing the difference before we start clicking around:
- **VS Code** is the **editor** — the program where you'll read and write every file in this course (Python code, HTML, CSS, everything).
- **The terminal** is a text-only way to give your computer instructions, instead of clicking icons. VS Code has one built directly inside it (View → Terminal, or `` Ctrl+` ``/`` Cmd+` ``) — this is the ONLY terminal we'll use all course. It looks scary at first (just a blinking cursor), but it's simply a place where you type a command, press Enter, and the computer does exactly that thing and shows you text back.
- **Git** is the **version control program** — it saves permanent snapshots of your project as you work. **GitHub** is a separate website that STORES a copy of those Git snapshots online — think of Git as your local "save history," and GitHub as the cloud backup/sharing layer on top of it. VS Code has Git support built in (the "Source Control" panel, a icon that looks like a branching line in the left sidebar) — we'll use it constantly, side by side with typed `git` commands, so you get comfortable with both.

**Step 0 — Open VS Code and open your project folder**

Open VS Code. From the very first click of this course, we do everything from inside it — we will never manually open a separate Command Prompt/Terminal/Finder window.

**Step 1 — Confirm Python is installed**

Open VS Code's integrated terminal now: click **Terminal → New Terminal** in the top menu (or press `` Ctrl+` `` on Windows/Linux, `` Cmd+` `` on Mac). A terminal panel opens at the bottom of the VS Code window — this is where every `💻 TYPE THIS` command in this course gets typed, from now on.

> 💻 **TYPE THIS**
> ```
> python --version
> ```
> Press Enter. You should see something like `Python 3.12.4` or higher printed back at you.

> ⚠️ **COMMON MISTAKES**
> - If you see `'python' is not recognized...` on Windows, Python wasn't added to PATH during install. Reinstall Python and make sure to check "Add Python to PATH".

**Step 2 — Create a folder for our project**

🔍 **WHAT THIS MEANS: Folders and "navigating" in the terminal**

A folder (or "directory") in the terminal works exactly like a folder on your Desktop that you'd normally double-click to open — except here you "open" it by typing its name. The terminal always has a "current folder" you're standing in, shown usually right before the blinking cursor.

> 💻 **TYPE THIS** (this creates a new folder called `djangoblog` and then moves you inside it)
> ```
> mkdir djangoblog
> cd djangoblog
> ```
> `mkdir` = "make directory." `cd` = "change directory," meaning "go inside this folder."

**Now open this folder as your VS Code workspace:** go to **File → Open Folder…**, and select the `djangoblog` folder you just created. VS Code will reload with `djangoblog` as your workspace — you'll see an empty file sidebar on the left. **From this point on, every new terminal you open in VS Code (`` Ctrl+` ``/`` Cmd+` ``) will automatically start already standing inside this folder** — this is exactly why we open the folder in VS Code this early, so we never have to manually `cd` into it again for the rest of the course. Re-open the integrated terminal now (Terminal → New Terminal) to confirm you're back inside `djangoblog`.

🔍 **WHAT THIS MEANS: The VS Code sidebar**

The panel on the left (the Explorer, the top icon in the far-left activity bar) shows every file and folder in your current workspace, and updates live as files get created — including files created by typing terminal commands, not just ones you click to create. Keep an eye on it throughout the course; it's how you'll visually confirm a command actually did what you expected.

**Step 3 — Create a virtual environment**

🔍 **WHAT THIS MEANS: Virtual environment**

Every Django project needs certain add-on packages of code (like Django itself). A **virtual environment** is like a clean, private toolbox just for this one project, so the tools (package versions) you install for THIS project don't clash with tools you might install for a different project later. Think of it as a separate, sealed box of Legos for each project, instead of one giant shared pile.

> 💻 **TYPE THIS**
> ```
> python -m venv venv
> ```
> This creates a folder named `venv` inside `djangoblog` — that folder IS your virtual environment (your private toolbox).

**Step 4 — Activate the virtual environment**

You have to "step inside" this toolbox every time you work on the project. This is called **activating**.

> 💻 **TYPE THIS**
> - Windows (PowerShell):
> ```
> venv\Scripts\activate
> ```
> - Mac/Linux:
> ```
> source venv/bin/activate
> ```

✅ **CHECKPOINT:** After activating, you should see `(venv)` appear at the very start of your terminal line, before everything else. This is Django-teacher-speak for "you're safely inside your project's toolbox." If you ever DON'T see `(venv)`, stop and re-run the activate command before doing anything else — this trips up beginners constantly for the entire course.

> ⚠️ **COMMON MISTAKES**
> - "I closed the terminal panel (or restarted VS Code) and now `(venv)` is gone." This is normal! Since we opened `djangoblog` as our VS Code workspace (a moment ago), every NEW integrated terminal automatically starts in the right FOLDER already — but it does NOT automatically re-activate the virtual environment. You'll need to run the activate command again each time you open a fresh terminal panel. It does not mean you did something wrong.
> - Windows PowerShell might say "running scripts is disabled on this system." Run this once: `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`, type `Y` to confirm, then try activating again.

**Step 4.5 — Install the VS Code Python extension and select this venv as your interpreter**

🔍 **WHAT THIS MEANS: Extensions**

VS Code is intentionally lightweight out of the box — you add capabilities through **extensions**, small add-on packages for the editor itself (completely separate from Python's own `pip` packages we installed a moment ago). Click the Extensions icon in the far-left activity bar (it looks like four small squares), search for **"Python"** (the official one, published by Microsoft), and click Install. This gives VS Code the ability to understand Python syntax, show helpful autocomplete, and correctly run/debug our code.

Once installed, tell VS Code to use OUR virtual environment specifically (not some other Python install on your computer): press `Ctrl+Shift+P` (`Cmd+Shift+P` on Mac) to open the **Command Palette** — 🔍 **WHAT THIS MEANS:** this is VS Code's universal search box for every action the editor can perform, and you'll use it often — type "Python: Select Interpreter," press Enter, and choose the one with a path containing `venv` (something like `./venv/bin/python` or `.\venv\Scripts\python.exe`).

✅ **CHECKPOINT:** Look at the bottom-right corner of the VS Code window (the status bar) — it should now display something mentioning `venv`, confirming VS Code itself knows to use our project's private toolbox, matching the `(venv)` we already see in the terminal.

**Step 5 — Install Django and friends**

🔍 **WHAT THIS MEANS: pip**

`pip` is Python's package installer — think of it as an app store, but for code libraries instead of apps. `pip install X` downloads library X and all the pieces it needs.

> 💻 **TYPE THIS** (make sure you still see `(venv)` first!)
> ```
> pip install "django>=5.2,<6.0" psycopg2-binary pillow python-dotenv
> ```
> - `django` = the web framework itself
> - `psycopg2-binary` = lets Django talk to PostgreSQL (we'll use this starting Session 4)
> - `pillow` = lets Python work with images (we'll use this for blog cover photos, Session 12)
> - `python-dotenv` = lets us keep secret settings (like passwords) in a separate file instead of typing them directly into our code

You'll see a bunch of text scroll by ending in something like `Successfully installed Django-5.2...`

**Step 6 — Create the actual Django project**

> 💻 **TYPE THIS**
> ```
> django-admin startproject config .
> ```
> Notice the dot ( `.` ) at the very end — don't forget it! It tells Django "set up the project files right here in this folder" instead of creating an extra nested folder.

🔍 **WHAT THIS MEANS: What did that command just create?**

Type `dir` (Windows) or `ls` (Mac) to see your files. You should see a new `config` folder and a file called `manage.py`. We'll explain every file inside `config` over the next two sessions — for now, just know: `manage.py` is the "remote control" you'll use to run commands on your project for the rest of the course.

**Step 7 — Run the development server**

> 💻 **TYPE THIS**
> ```
> python manage.py runserver
> ```

You'll see text ending with something like:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

Now open your web browser and go to: `http://127.0.0.1:8000/`

✅ **CHECKPOINT:** You should see a page that says "The install worked successfully! Congratulations!" with a rocket ship image. **This is a real HTTP response** — your browser (client) sent a GET request to `127.0.0.1:8000` (a special address meaning "this same computer"), and Django (running as a tiny practice server) sent back an HTML response. You just completed the exact request/response cycle we drew on the whiteboard in Part A.

To stop the server, click back in your terminal and press `Ctrl + C`.

> ⚠️ **COMMON MISTAKES**
> - `Error: That port is already in use` — you probably have another `runserver` still running in a different terminal window. Close it, or run `python manage.py runserver 8001` to use a different port number.
> - Nothing loads in the browser — double check the terminal actually says "Starting development server," and that you typed the address exactly as `127.0.0.1:8000` (not `127.0.0.1.8000` or missing the colon).

---

### Part C: Setting up our project skeleton for the whole course (45 minutes)

**Step 1 — Create our "app"**

🔍 **WHAT THIS MEANS: Project vs. App**

A Django **project** is the whole website (the `config` folder controls project-wide settings). An **app** is one self-contained feature inside that project — like a drawer inside a filing cabinet. Our entire blog feature will live inside one app that we'll simply call `blog`. Bigger real-world sites might have several apps (e.g., `blog`, `payments`, `notifications`), but one app is exactly right for us.

> 💻 **TYPE THIS**
> ```
> python manage.py startapp blog
> ```
> This creates a new `blog` folder full of starter files. We'll fill these in over the coming weeks.

**Step 2 — Tell Django our new app exists**

Django doesn't automatically know about the `blog` folder just because it exists — we have to register it.

In the VS Code file Explorer sidebar (on the left — you should already see `config`, `blog`, and `manage.py` listed there, since VS Code updates it live as terminal commands create new files), click to expand the `config` folder, then click `settings.py` to open it in the editor.

🔍 **WHAT THIS MEANS: settings.py**

This file is the control panel for your entire project — database connection, installed apps, security settings, everything. We will come back to this file many times throughout the course.

Find the section that looks like this (near the top):

> 📄 **CODE** — `config/settings.py`
> ```python
> INSTALLED_APPS = [
>     'django.contrib.admin',
>     'django.contrib.auth',
>     'django.contrib.contenttypes',
>     'django.contrib.sessions',
>     'django.contrib.messages',
>     'django.contrib.staticfiles',
> ]
> ```

Add `'blog',` as a new line at the bottom of that list, so it becomes:

> 📄 **CODE** — `config/settings.py`
> ```python
> INSTALLED_APPS = [
>     'django.contrib.admin',
>     'django.contrib.auth',
>     'django.contrib.contenttypes',
>     'django.contrib.sessions',
>     'django.contrib.messages',
>     'django.contrib.staticfiles',
>     'blog',
> ]
> ```

> 🔍 **WHAT THIS MEANS:** Everything starting with `django.contrib.` is a built-in feature Django ships with for free — `admin` gives you an admin dashboard (Session 6), `auth` handles logins (Session 14), etc. Adding `'blog'` tells Django "also load the app I just created."

**Step 3 — Prepare our secrets file (used starting Session 4)**

In the VS Code Explorer sidebar, right-click the empty space below your files and choose **New File**, then type exactly `.env` and press Enter. We'll leave it empty for now and fill it in during Session 4.

🔍 **WHAT THIS MEANS:** From now on, whenever these instructions say "create a new file," this is the method — right-click in the Explorer sidebar (either on the root, or on a specific folder to create the file inside it) → **New File** → type the exact filename. You'll do this dozens of times over the course.

**Step 4 — Tell Git to ignore files we never want saved/shared**

🔍 **WHAT THIS MEANS: Git and .gitignore**

Git is a tool that saves "snapshots" (called **commits**) of your project over time, so you can undo mistakes and track your progress — like a very powerful "Undo history" for your whole folder, not just one file. We don't want Git saving our virtual environment (huge, and easy to recreate) or our `.env` file (contains secrets/passwords) — a `.gitignore` file tells Git which files to always skip.

> 💻 **TYPE THIS**
> ```
> git init
> ```
> 🔍 **WHAT THIS MEANS:** This turns your `djangoblog` folder into a Git repository — from this moment on, Git is watching this folder for changes. Look at the VS Code activity bar on the far left: a new icon (branching lines, the **Source Control** panel) should now show a number badge — that's Git noticing every file in the folder as a brand-new, not-yet-saved change.

Create a new file named exactly `.gitignore` in your `djangoblog` folder (same New File method as Step 3) with this content:

> 📄 **CODE** — `.gitignore`
> ```
> venv/
> .env
> __pycache__/
> *.pyc
> db.sqlite3
> media/
> ```

**Step 5 — Create the GitHub repository and connect it**

🔍 **WHAT THIS MEANS: Local repository vs. remote repository**

Right now, Git is only saving snapshots on YOUR computer (a "local" repository) — nothing has been backed up anywhere else yet. A **remote** repository is a copy of that same history stored on a server elsewhere — in our case, on GitHub.com. We connect the two ONCE, and from then on, every `git push` sends our local commits up to GitHub.

There are two ways to do this — **use whichever you find easier; both end up in exactly the same place:**

**Option A — the VS Code button (simplest for beginners):**
1. Click the **Source Control** icon in the VS Code activity bar (left side).
2. Click **"Publish to GitHub"** (a button VS Code shows automatically once it detects a Git repository with no remote yet).
3. If prompted, sign in to GitHub through the browser window that opens, and authorize VS Code.
4. Choose **"Publish to GitHub public repository"** (or private, if you'd prefer only you can see it — either is fine for this course), confirm the name `djangoblog`, and confirm.

VS Code will create the repository on GitHub.com AND connect your local folder to it, automatically, in one step.

**Option B — doing it manually (good to understand what Option A did for you):**
1. Go to github.com in your browser, click the **+** icon (top right) → **New repository**.
2. Name it `djangoblog`, leave it Public or Private (your choice), and **do NOT** check "Add a README" (we already have our own project here, and starting with a README on GitHub would conflict with our local files).
3. Click **Create repository**. GitHub will show you a page with some commands, including one starting with `git remote add origin`. Copy YOUR exact URL from that page.
4. Back in VS Code's integrated terminal:
> 💻 **TYPE THIS** (replace the URL with the exact one GitHub showed you)
> ```
> git remote add origin https://github.com/YOUR-USERNAME/djangoblog.git
> git branch -M main
> ```
> 🔍 **WHAT THIS MEANS:** `git remote add origin <url>` tells your LOCAL Git "here's where the remote copy lives, and let's nickname it `origin`" (a near-universal convention — almost every Git project calls its main remote `origin`). `git branch -M main` makes sure your primary line of work is named `main`, matching GitHub's modern default.

**Step 6 — Make your first commit and push it to GitHub**

🔍 **WHAT THIS MEANS: Staging, committing, and pushing — the three-step rhythm you'll repeat all course**

Every single time you save progress in Git, you do three things, in order: **stage** (mark which changed files you want to include in this snapshot), **commit** (actually take the snapshot, with a short message describing what changed), **push** (upload that snapshot to GitHub). Let's do all three, both ways, so you're comfortable with either:

**Using the VS Code Source Control panel (recommended day-to-day):**
1. Click the **Source Control** icon in the activity bar. You'll see a list of every new/changed file (right now, everything — this is our very first commit).
2. Hover over "Changes" and click the **+** icon next to it to stage ALL files at once (or stage files one at a time by hovering over each and clicking its individual **+**).
3. Type a short message in the text box at the top: `Project skeleton: Django installed, blog app created`.
4. Click the blue **Commit** button (or press `Ctrl+Enter`/`Cmd+Enter`).
5. Click **Sync Changes** (or **Push**, depending on your VS Code version) to actually upload it to GitHub.

**Using the integrated terminal (the exact same result, typed instead of clicked):**
> 💻 **TYPE THIS**
> ```
> git add .
> git commit -m "Project skeleton: Django installed, blog app created"
> git push -u origin main
> ```
> 🔍 **WHAT THIS MEANS:** `git add .` stages every changed file in the current folder (the dot means "everything here"). `git commit -m "..."` takes the snapshot with your message attached. `git push -u origin main` uploads it to the `origin` remote's `main` branch — the `-u` flag is only needed this very first time, and it tells Git to remember this pairing, so every future push in this project can just be the shorter `git push`.

**Throughout the rest of this course, both methods work identically — we'll show the terminal version for consistency, but feel free to use the Source Control panel's buttons instead whenever you prefer clicking to typing.**

✅ **CHECKPOINT for the whole session:** Run `python manage.py runserver` one more time and confirm the rocket ship page still loads. Then go to `https://github.com/YOUR-USERNAME/djangoblog` in your browser and refresh — you should see your actual project files sitting there on GitHub, with your commit message showing. **This is now a real, backed-up, cloud-hosted project**, not just something living on one laptop. You're done for today!

> ⚠️ **COMMON MISTAKES**
> - `fatal: not a git repository` — you ran a `git` command from the wrong folder, or forgot `git init`. Check the integrated terminal is standing inside `djangoblog` (it should be, automatically, per Step 2 earlier).
> - `Author identity unknown` when committing — Git needs to know your name/email once per computer. Run: `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`, then try committing again.
> - Pushing asks for a username/password and rejects a normal password — GitHub no longer accepts plain passwords over the terminal. If Option A (the VS Code button) didn't already sign you in, use VS Code's sign-in flow (Source Control panel → the "..." menu → "Sign in with GitHub") rather than typing credentials directly.
> - You don't see your `.env` file or `venv` folder on GitHub after pushing — **this is correct and intentional!** That's exactly what `.gitignore` is for (Step 4). If you DO see them, double-check `.gitignore` was created and saved BEFORE your first `git add .`.

**Homework (optional, 15 min):** Watch any 5-minute "what is an API" video on YouTube — just to hear the request/response idea explained a second way before next class.

---

---
*Full code for this session is in [`solution/`](./solution/).*
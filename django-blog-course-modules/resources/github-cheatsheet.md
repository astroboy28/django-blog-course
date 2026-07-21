[⬅ Back to course overview](../README.md)

---

# Appendix E — GitHub Cheat Sheet

| Situation | What to do |
|---|---|
| Starting a brand-new project (Session 1 only) | `git init` → create `.gitignore` → **Publish to GitHub** via VS Code's Source Control panel (or manually: create the repo on github.com, then `git remote add origin <url>` + `git branch -M main`) |
| End of every session | Stage → Commit with a clear message → `git push` (or click Sync Changes) |
| Want to see your project on the web | Visit `https://github.com/YOUR-USERNAME/djangoblog` — refresh after any push |
| Made a mistake in your last commit message | `git commit --amend -m "correct message"` (only safe if you haven't pushed yet) |
| Want to see your commit history | `git log --oneline`, or click the Source Control panel's history/graph view in VS Code |
| Forgot to `git init` before adding files | No problem — `git init` still works any time; it just starts tracking from that point forward |
| Accidentally committed `.env` or `venv/` before adding `.gitignore` | Add them to `.gitignore` now, then run `git rm -r --cached venv .env` followed by a new commit — this tells Git to stop tracking them going forward (past commits will still contain them, which is a good reason to always set up `.gitignore` FIRST, like we did in Session 1) |
| VS Code won't let you push (asks to sign in) | Source Control panel → "..." menu (top right of the panel) → **Sign in with GitHub**, and follow the browser prompt to authorize |

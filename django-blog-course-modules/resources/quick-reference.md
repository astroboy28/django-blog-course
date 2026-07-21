[⬅ Back to course overview](../README.md)

---

# Appendix D — Quick Reference: Commands You'll Type Constantly

```bash
# Every single time you sit down to work:
# 1. Open VS Code, then File → Open Recent → djangoblog (or File → Open Folder)
# 2. Open the integrated terminal: Ctrl+` (Cmd+` on Mac)
# 3. Activate your virtual environment:
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# After editing models.py:
python manage.py makemigrations
python manage.py migrate

# To run your site locally:
python manage.py runserver

# To explore your data with Python:
python manage.py shell

# To save AND back up your progress on GitHub (do this at the end of every session):
git add .
git commit -m "describe what you changed"
git push
```

🔍 **Reminder:** every one of these `git` commands has an equivalent button in VS Code's **Source Control** panel (the branching-lines icon in the activity bar) — stage with the `+` icon, type your message in the box at the top, click **Commit**, then click **Sync Changes**/**Push**. Both approaches do the exact same thing; use whichever you prefer.

---

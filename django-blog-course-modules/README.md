# Learn Django + PostgreSQL by Building a Blog — Complete Beginner Course

**For students with ZERO coding experience.** 22 class sessions, 81 hours total, September 2 – October 30.

**Tools used for the entire course:** VS Code as the only editor/IDE, and Git + GitHub for version control from the very first session.

**What you'll build:** A real website called "DjangoBlog" — free accounts, blog posts with photos, pagination, and per-user edit/delete permissions.

Each module below is one class session. Every module folder contains:
- `README.md` — the full lesson: explanations, step-by-step instructions, exact commands, and all code with commentary
- `solution/` — the actual code files introduced or changed in that session, ready to reference or copy in

Reference material that isn't tied to one session lives in [`resources/`](./resources/):
- [Glossary](./resources/glossary.md) — every term defined across the course, in one place
- [Final project file structure](./resources/file-structure.md)
- [Session-to-hours map](./resources/hours-map.md)
- [Quick command reference](./resources/quick-reference.md)
- [GitHub cheat sheet](./resources/github-cheatsheet.md)

---

## Table of Contents

### Client-Server, HTTP, Environment Setup

- [Module 01 — Session 1 (September 2 (3 hours))](./module-01/README.md)

### MTV, URL, View, Template

- [Module 02 — Session 2 (September 3 (3 hours))](./module-02/README.md)
- [Module 03 — Session 3 (September 4 (3 hours))](./module-03/README.md)

### PostgreSQL, Models, Migrations

- [Module 04 — Session 4 (September 8 (3 hours))](./module-04/README.md)
- [Module 05 — Session 5 (September 10 (3 hours))](./module-05/README.md)

### ORM, QuerySet, Relations, Admin Interface

- [Module 06 — Session 6 (September 11 (3 hours))](./module-06/README.md)
- [Module 07 — Session 7 (September 14 (6 hours))](./module-07/README.md)

### List View, Detail View, Create, Edit, Delete, Class-Based Views

- [Module 08 — Session 8 (September 15 (3 hours))](./module-08/README.md)
- [Module 09 — Session 9 (September 16 (3 hours))](./module-09/README.md)
- [Module 10 — Session 10 (September 17 (6 hours))](./module-10/README.md)

### Forms, ModelForms, Validation, Error Display

- [Module 11 — Session 11 (September 18 (3 hours))](./module-11/README.md)
- [Module 12 — Session 12 (September 28 (3 hours))](./module-12/README.md)
- [Module 13 — Session 13 (October 5 (3 hours))](./module-13/README.md)

### User Registration, Login/Logout, Per-User Data Management

- [Module 14 — Session 14 (October 6 (3 hours))](./module-14/README.md)
- [Module 15 — Session 15 (October 8 (6 hours))](./module-15/README.md)
- [Module 16 — Session 16 (October 13 (3 hours))](./module-16/README.md)

### Screen Consolidation, Bug Fixes, UI Improvements, Presentations & Reviews

- [Module 17 — Session 17 (October 15 (6 hours))](./module-17/README.md)
- [Module 18 — Session 18 (October 16 (3 hours))](./module-18/README.md)
- [Module 19 — Session 19 (October 19 (3 hours))](./module-19/README.md)
- [Module 20 — Session 20 (October 23 (6 hours))](./module-20/README.md)
- [Module 21 — Session 21 (October 29 (3 hours))](./module-21/README.md)
- [Module 22 — Session 22 (October 30 (3 hours))](./module-22/README.md)

---

## Suggested repo structure

```
djangoblog-course/
├── README.md              <- this file
├── module-01/
│   ├── README.md
│   └── solution/
├── module-02/
│   ├── README.md
│   └── solution/
├── ...
├── module-22/
│   ├── README.md
│   └── solution/
└── resources/
    ├── glossary.md
    ├── file-structure.md
    ├── hours-map.md
    ├── quick-reference.md
    └── github-cheatsheet.md
```

> **Note on `solution/` folders:** each one contains the code that was introduced or changed *during that specific session*, at the exact file path it belongs at in the final project (e.g. `solution/blog/models.py`). Files that don't change in a given session simply don't appear in that module's `solution/` folder — carry forward whatever you built in the previous module. Where a session shows a snippet being added to an existing file (rather than a full file), that's preserved as-is with a comment header noting which step it's from, matching exactly what's taught in that module's `README.md`.
[⬅ Back to course overview](../README.md)

---

# Appendix A — Full Glossary (every "WHAT THIS MEANS" term in one place)

| Term | Plain-English definition |
|---|---|
| Client | The program requesting something (usually your browser) |
| Server | The program receiving requests and sending back responses |
| HTTP | The agreed "language" clients and servers use to talk |
| Request / Response | What the client sends / what the server sends back |
| GET / POST | "Give me a page" vs. "here's data I'm submitting" |
| Status code | A 3-digit number describing what happened (200 OK, 404 Not Found, 403 Forbidden, 302 redirect, 500 server error) |
| Terminal | A text-only way to control your computer |
| Virtual environment | A private, isolated toolbox of packages for one project |
| pip | Python's package installer |
| Framework | Pre-written code that handles common, repetitive tasks |
| MTV | Model (data) / Template (HTML) / View (logic) |
| URLconf | The "front desk" matching web addresses to views |
| Template variable `{{ }}` | A fill-in-the-blank in an HTML template |
| Template tag `{% %}` | Logic inside a template (loops, conditionals, inheritance) |
| Template inheritance | One shared base layout, with "blocks" child pages fill in |
| Static files | Developer-created files that don't change per visitor (CSS, JS) |
| Media files | User-uploaded files (images) |
| Database | A program that stores data permanently and safely |
| Table / row / column | A database's version of a spreadsheet / one record / one category |
| Model | Python code describing one database table |
| Migration | A file describing one change to your database structure |
| ORM | Lets you query a database using Python instead of raw SQL |
| QuerySet | A (lazy) set of database results |
| Lazy | The database isn't actually asked anything until you use the results |
| ForeignKey | A "one-to-many" relationship (one category, many posts) |
| ManyToManyField | A "many-to-many" relationship (many posts, many tags) |
| on_delete | What happens to related rows when the "one" side is deleted |
| Admin interface | Django's built-in dashboard for managing data |
| Superuser | An account with full admin dashboard access |
| Class-Based View (CBV) | A view written as a Python class, often using Django's ready-made generic views |
| Function-Based View (FBV) | A view written as a plain Python function |
| Mixin | A small class adding one extra behavior to another class |
| ModelForm | A form class automatically tied to a Model's fields |
| Field-level validation | A `clean_<fieldname>` method checking one field |
| Form-level validation | A `clean` method checking multiple fields together |
| CSRF token | A hidden, unique value protecting forms from a specific attack |
| enctype="multipart/form-data" | Required HTML form attribute for file uploads |
| Session / Cookie | How a server "remembers" who's logged in across requests |
| Hashing | One-way password scrambling; can't be reversed, only compared |
| Signal | "When X happens anywhere, automatically also run Y" |
| DEBUG | Whether Django shows detailed (dev) or generic (production) error pages |
| SECRET_KEY | A private key Django uses for security-critical signing |
| ALLOWED_HOSTS | Which domain names are allowed to serve your site |
| WSGI / gunicorn | The standard way a real production server runs a Python web app |
| VS Code | Our code editor for the entire course — where we write every file and run every command |
| Integrated terminal | The terminal panel built into VS Code (`` Ctrl+` ``/`` Cmd+` ``); we never use a separate terminal app |
| Extension | An add-on that gives VS Code new abilities (e.g., the Python extension) |
| Git | The program that saves permanent snapshots ("commits") of your project over time |
| Repository ("repo") | A project folder that Git is tracking the history of |
| Commit | One saved snapshot of your project, with a message describing what changed |
| Stage | Marking which changed files should be included in the next commit |
| GitHub | A website that stores a cloud copy ("remote") of your Git repository |
| Remote / origin | The nickname Git uses for "the copy of this repo stored on GitHub" |
| Push | Uploading your local commits to GitHub |
| Source Control panel | VS Code's built-in visual interface for staging, committing, and pushing with Git |

---

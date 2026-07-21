# --- Step 1 — Style message categories ---
from django.contrib.messages import constants as messages
MESSAGE_TAGS = {messages.ERROR: "danger"}

# --- Step 1 — Set up a fake "email" system for local development ---
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

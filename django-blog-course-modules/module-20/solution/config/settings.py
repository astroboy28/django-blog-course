# --- Step 1 — Make DEBUG and other sensitive settings environment-driven ---
DEBUG = os.getenv("DEBUG", "False") == "True"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "").split(",")
SECRET_KEY = os.getenv("SECRET_KEY")

# --- Step 3 — Set up static file serving for production with WhiteNoise ---
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    # ...all your other existing middleware stays exactly where it was...
]

STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

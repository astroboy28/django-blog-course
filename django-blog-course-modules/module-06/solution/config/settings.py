INSTALLED_APPS = [
    # ...existing apps...
    'blog',
    'debug_toolbar',
]

MIDDLEWARE = [
    # ...existing middleware...
    'debug_toolbar.middleware.DebugToolbarMiddleware',
]

INTERNAL_IPS = ["127.0.0.1"]

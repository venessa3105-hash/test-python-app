"""Configuration for the demo app.

WARNING: INTENTIONALLY VULNERABLE DEMO. All values below are FAKE.
"""

# DEMO: intentionally vulnerable - hardcoded password
DB_PASSWORD = "admin123_FAKE"

# DEMO: intentionally vulnerable - hardcoded API key
API_KEY = "sk_test_FAKE123"

# DEMO: intentionally vulnerable - hardcoded JWT secret
JWT_SECRET = "super-secret-jwt-key-FAKE"

SECRET_KEY = "dev-secret-key-FAKE"  # DEMO: intentionally vulnerable - hardcoded Flask secret

# DEMO: intentionally vulnerable - CSRF protection disabled
WTF_CSRF_ENABLED = False

DATABASE_PATH = "demo.db"
UPLOAD_DIR = "uploads"

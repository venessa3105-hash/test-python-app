# vulnerable-demo-app

> **WARNING: This is an intentionally vulnerable demo application built only to test a security scanner (AI Vulnerability Scanner). It must NEVER be deployed or exposed to a network.**

All credentials, keys and data in this repo are fake. Every vulnerable spot is marked with a `# DEMO: intentionally vulnerable` comment.

## Files
- `app.py` - Flask routes (eval/exec, command injection, open redirect, path traversal, debug mode, insecure cookie, CSRF disabled)
- `utils.py` - helpers (pickle/yaml deserialization, weak token generation, JWT without verification, requests without timeout, bare except)
- `db.py` - SQLite helpers (SQL injection, MD5 password hashing)
- `config.py` - hardcoded fake secrets

## Scanning
`.github/workflows/security-review.yml` calls the reusable scanner workflow from `venessa3105-hash/AI-Vulnerability-Scanner-` on every push to `main`.

Required repo secrets: `TARGET_GITHUB_TOKEN`, `SONAR_TOKEN`, `GROQ_API_KEY`.

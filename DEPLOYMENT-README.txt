ICT IN EDUCATION - DEPLOYMENT

This project is prepared for Render (Python web service).

Render settings:
Build command: pip install -r requirements.txt
Start command: gunicorn app:app

Publish steps:
1. Create a new GitHub repository.
2. Upload the contents of this folder (app.py, templates, static, requirements.txt, Procfile, render.yaml).
3. In Render, create a New Web Service and connect the GitHub repository.
4. Use the build and start commands above, then deploy.
5. Render will provide a public HTTPS URL to share.

IMPORTANT: The SQLite database is stored locally by default. On free hosting, local files may be temporary and comments may be lost after a restart/redeploy. For persistent comments, configure a persistent disk and set DATABASE_PATH to a path on that disk, or use a managed database.

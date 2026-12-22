ICT IN EDUCATION - FLASK BLOG

1. Install Python 3.10 or newer.
2. Open this project folder in VS Code.
3. Open the terminal in VS Code.
4. Create a virtual environment (recommended):
   python -m venv venv

5. Activate it:
   Windows PowerShell:
   .\venv\Scripts\Activate.ps1

6. Install Flask:
   pip install -r requirements.txt

7. Run the website:
   python app.py

8. Open this address in your browser:
   http://127.0.0.1:5000

FEATURES
- Responsive blog layout inspired by the supplied reference screenshots
- ICT in Education articles in English
- Article detail pages
- Search
- Share article
- Comment form saved in SQLite database
- About page

NOTES
- The first run creates database.db automatically.
- Article images are loaded from Unsplash, so internet access is needed to display them.
- Change app.secret_key before deploying publicly.
- This is a starter blog. It does not include an admin dashboard yet.

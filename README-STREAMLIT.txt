ICT IN EDUCATION - STREAMLIT VERSION

This project has been converted from Flask to Streamlit for Streamlit Community Cloud.

DEPLOY SETTINGS:
Repository: shamsdev-pakistan/ICT-In-Education
Branch: main
Main file path: streamlit_app.py

The homepage, 12 English articles, search, article detail pages, About page and comment form are included.
Comments are stored in SQLite. Note: on free cloud hosting, local SQLite data may not be permanent and can be lost when the app restarts/redeploys. For permanent public comments, connect a hosted database later.

To run locally:
  pip install -r requirements.txt
  streamlit run streamlit_app.py

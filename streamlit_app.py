import json
import sqlite3
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="ICT In Education", page_icon="📚", layout="wide")

ROOT = Path(__file__).parent
DB_PATH = ROOT / "comments.db"
POSTS = json.loads((ROOT / "posts_data.json").read_text(encoding="utf-8"))

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")

def get_comments(post_id):
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute(
            "SELECT name, message, created_at FROM comments WHERE post_id=? ORDER BY id DESC",
            (post_id,)
        ).fetchall()

def add_comment(post_id, name, message):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO comments (post_id, name, message) VALUES (?, ?, ?)",
            (post_id, name[:80], message[:1500])
        )

init_db()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800&family=Kalam:wght@400;700&display=swap');
.stApp { background: #55c2ca; color: #526366; font-family: 'Nunito Sans', Arial, sans-serif; }
.block-container { max-width: 1050px; padding-top: 1.2rem; }
.hero-box { border-radius: 3px; padding: 34px 18px 42px; text-align:center; color:white;
 background: linear-gradient(135deg,rgba(0,65,68,.88),rgba(0,112,116,.70)), url('https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1600') center/cover; }
.hero-box .eyebrow { letter-spacing:3px; font-size:12px; font-weight:800; text-transform:uppercase; }
.hero-box h1 { font-family:'Kalam',cursive; font-size:clamp(38px,6vw,64px); color:white; margin:8px 0; }
.hero-box p { color:white; margin:0; }
.intro { text-align:center; color:white; padding:15px 0 20px; }
.intro h2 { font-family:'Kalam',cursive; color:white; }
.post-card { background:#f3ffff; padding:24px 26px; margin:0 0 20px; border-radius:2px; box-shadow:0 2px 8px #14666a12; }
.post-card h3 { font-family:'Kalam',cursive; font-size:26px; color:#171d1d; margin:0 0 8px; }
.meta { color:#929b9c; font-size:14px; margin-bottom:14px; }
.excerpt { color:#526366; font-size:17px; line-height:1.7; }
.article-box { background:#f3ffff; padding:28px; margin-top:18px; }
.article-box h1,.article-box h2 { font-family:'Kalam',cursive; color:#182020; }
.article-box p { color:#526366; font-size:17px; line-height:1.85; }
.article-img { width:100%; max-height:380px; object-fit:cover; margin:10px 0 20px; }
.footer { text-align:center; color:white; padding:30px 5px; }
div.stButton > button { background:#48b7c0; color:white; border:0; border-radius:2px; font-weight:800; }
div.stButton > button:hover { background:#269ba5; color:white; border:0; }
[data-testid="stSidebar"] { background:#f3ffff; }
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Home"
if "selected_post" not in st.session_state:
    st.session_state.selected_post = 0

st.markdown("""
<div class="hero-box">
  <div class="eyebrow">Technology • Teaching • Learning</div>
  <h1>ICT In Education</h1>
  <p>Inspiring smarter ways to learn and teach</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ICT In Education")
    if st.button("Home", use_container_width=True):
        st.session_state.page = "Home"
        st.rerun()
    if st.button("About Us", use_container_width=True):
        st.session_state.page = "About"
        st.rerun()
    st.markdown("---")
    st.caption("Explore articles about technology, teaching and learning.")

if st.session_state.page == "About":
    st.markdown("""
    <div class="article-box">
    <h1>About ICT In Education</h1>
    <p>ICT In Education is an educational blog focused on the role of Information and Communication Technology in teaching and learning.</p>
    <p>Our aim is to explain digital learning, educational tools, online education, smart classrooms, digital skills, and emerging technologies in clear and useful language.</p>
    <p>We believe technology should support teachers, empower students, and make learning more accessible, engaging, and meaningful.</p>
    </div>
    """, unsafe_allow_html=True)
elif st.session_state.page == "Article":
    idx = st.session_state.selected_post
    post = POSTS[idx]
    st.button("← Back to Articles", on_click=lambda: st.session_state.update(page="Home"))
    st.markdown(f'<div class="article-box"><div class="meta">{post["category"]} &nbsp; {post["date"]}</div><h1>{post["title"]}</h1><img class="article-img" src="{post["image"]}"><div>', unsafe_allow_html=True)
    for paragraph in post["body"].split("\n\n"):
        st.markdown(paragraph)
    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown('<div class="article-box"><h2 id="comments">Leave a Comment</h2></div>', unsafe_allow_html=True)
    with st.form(f"comment_form_{idx}"):
        name = st.text_input("Your name", max_chars=80)
        message = st.text_area("Your comment", max_chars=1500)
        submitted = st.form_submit_button("Post Comment")
        if submitted:
            if name.strip() and message.strip():
                add_comment(idx + 1, name.strip(), message.strip())
                st.success("Your comment has been submitted.")
                st.rerun()
            else:
                st.warning("Please enter your name and comment.")
    st.markdown('<div class="article-box"><h2>Comments</h2></div>', unsafe_allow_html=True)
    comments = get_comments(idx + 1)
    if comments:
        for cname, cmessage, created in comments:
            st.markdown(f'<div class="post-card"><strong>{cname}</strong><p>{cmessage}</p><small>{created}</small></div>', unsafe_allow_html=True)
    else:
        st.info("Be the first to comment on this article.")
else:
    st.markdown('<div class="intro"><h2>Explore ICT in Education</h2><p>Articles, ideas, and practical insights about technology in teaching and learning.</p></div>', unsafe_allow_html=True)
    query = st.text_input("Search educational articles...", placeholder="Search by title, topic or keyword")
    matches = []
    for i, p in enumerate(POSTS):
        searchable = " ".join([p["title"], p["category"], p["excerpt"], p["body"]]).lower()
        if not query or query.lower() in searchable:
            matches.append((i, p))
    if query:
        st.caption(f'Search results for: {query}')
    if not matches:
        st.info("No articles found. Try another search term.")
    for idx, post in matches:
        st.markdown(f"""
        <div class="post-card">
          <h3>{post["title"]}</h3>
          <div class="meta">{post["category"]} &nbsp; {post["date"]}</div>
          <div style="display:flex;gap:20px;align-items:flex-start;flex-wrap:wrap">
            <img src="{post["image"]}" style="width:138px;height:138px;object-fit:cover">
            <div class="excerpt" style="flex:1;min-width:220px">{post["excerpt"]}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("READ MORE  →", key=f"read_{idx}"):
            st.session_state.selected_post = idx
            st.session_state.page = "Article"
            st.rerun()

st.markdown('<div class="footer">© 2026 ICT In Education. All rights reserved.<br><small>Designed to support digital learning and education.</small></div>', unsafe_allow_html=True)

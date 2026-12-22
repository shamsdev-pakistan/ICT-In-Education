from flask import Flask, render_template, request, redirect, url_for, flash, abort
import sqlite3
import os
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_PATH = Path(os.environ.get("DATABASE_PATH", str(Path(__file__).with_name("database.db"))))

POSTS = [
    {
        "title": "What Is ICT in Education? A Complete Introduction",
        "category": "ICT Basics",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1000",
        "excerpt": "Information and Communication Technology (ICT) is changing how teachers teach and how students learn. Explore the meaning of ICT, its tools, and its role in modern education.",
        "body": """Information and Communication Technology (ICT) in education refers to the use of digital technologies and communication tools to support teaching, learning, research, and educational management.

Examples include computers, tablets, projectors, educational software, the internet, learning management systems, and online classrooms. These tools can help teachers present information in different ways and give students more opportunities to explore ideas.

ICT does not replace good teaching. Instead, it can support teachers by making lessons more engaging, helping learners access resources, and allowing communication beyond the classroom. Successful use of ICT requires suitable devices, reliable access, teacher training, and responsible digital habits."""
    },
    {
        "title": "Importance of ICT in Modern Education",
        "category": "Importance of ICT",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=1000",
        "excerpt": "Discover how technology can improve access to learning materials, classroom participation, collaboration, and educational opportunities.",
        "body": """ICT is important in modern education because it can make information easier to access and learning more flexible. Students can use digital libraries, recorded lessons, simulations, and online resources to study topics in greater depth.

Teachers can use presentations, videos, quizzes, and collaborative platforms to explain concepts and check understanding. ICT can also connect learners and educators across different locations.

Technology is most effective when it is selected to meet a clear learning objective. Schools should combine digital tools with discussion, practice, reading, and face-to-face support."""
    },
    {
        "title": "Benefits of ICT for Teachers and Students",
        "category": "Benefits",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1427504494785-3a9ca7044f45?w=1000",
        "excerpt": "From interactive lessons to wider learning resources, ICT offers benefits for both teachers and students when used thoughtfully.",
        "body": """ICT can support students with access to varied learning materials, interactive activities, and opportunities to learn at their own pace. It can help learners practise skills and review lessons when resources are available online.

For teachers, digital tools can support lesson preparation, classroom presentations, communication, assessment, and the sharing of resources. Online collaboration tools can also help students work together on projects.

The benefits depend on thoughtful planning. Teachers should choose tools that are accessible, safe, age-appropriate, and connected to the lesson goals."""
    },
    {
        "title": "Digital Learning and the Modern Classroom",
        "category": "Digital Learning",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=1000",
        "excerpt": "Learn how digital learning combines technology, teaching methods, and educational content to create flexible learning experiences.",
        "body": """Digital learning uses digital resources and technologies to support learning. It may happen in a classroom, at home, or through a combination of in-person and online activities.

Examples include video lessons, interactive exercises, digital textbooks, online discussion spaces, and learning management systems. A well-designed digital lesson gives students clear instructions, useful feedback, and meaningful opportunities to practise.

Digital learning works best when it is inclusive. Schools should consider device access, internet availability, accessibility needs, and the level of support students require."""
    },
    {
        "title": "How Smart Classrooms Support Better Learning",
        "category": "Smart Classrooms",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1588072432836-e10032774350?w=1000",
        "excerpt": "Explore classroom technology such as interactive displays, projectors, learning devices, and digital content.",
        "body": """A smart classroom uses technology to support teaching and student participation. It may include an interactive display, projector, teacher computer, student devices, internet access, and educational applications.

These tools can help teachers show diagrams, videos, demonstrations, and interactive activities. Students may use digital resources to research, create presentations, and collaborate.

A smart classroom is not defined by expensive equipment alone. Clear teaching goals, reliable maintenance, accessible content, and teacher confidence are equally important."""
    },
    {
        "title": "E-Learning and Online Education",
        "category": "E-Learning",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=1000",
        "excerpt": "Understand online education, virtual classrooms, recorded lessons, and the skills students need to learn successfully online.",
        "body": """E-learning is learning supported by electronic technologies, often through the internet. Online education can include live virtual classes, recorded lectures, digital assignments, discussion forums, and online assessments.

It can provide flexibility for learners who cannot attend a physical classroom. However, students need a suitable study routine, access to learning materials, and opportunities to ask questions and receive feedback.

Effective online education combines well-organised content, interaction, assessment, and teacher support rather than simply placing notes on a website."""
    },
    {
        "title": "Educational Software and Applications",
        "category": "ICT Tools",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=1000",
        "excerpt": "A practical introduction to educational apps, classroom platforms, digital quizzes, and tools for creating learning content.",
        "body": """Educational software and applications are programs designed to support learning, teaching, and school activities. They include digital whiteboards, presentation tools, learning platforms, reading applications, coding environments, and quiz tools.

Before choosing an application, educators should consider its learning value, ease of use, privacy practices, accessibility, cost, and compatibility with school devices.

The best tool is the one that helps students achieve a learning goal. Technology should support the lesson rather than distract from it."""
    },
    {
        "title": "The Role of Artificial Intelligence in Education",
        "category": "Artificial Intelligence",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=1000",
        "excerpt": "Explore possible uses of AI for personalised practice, teacher support, feedback, and responsible learning.",
        "body": """Artificial intelligence (AI) is becoming part of educational technology. AI-powered tools may help explain concepts, generate practice questions, provide language support, and assist teachers with planning or routine tasks.

AI outputs can contain mistakes or bias, so students and teachers should verify important information. Learners should use AI to support understanding, not to misrepresent someone else's work as their own.

Schools should establish clear guidance about privacy, academic honesty, transparency, and age-appropriate use."""
    },
    {
        "title": "Challenges of Using ICT in Education",
        "category": "Challenges",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=1000",
        "excerpt": "Technology can create opportunities, but schools must also address connectivity, affordability, training, safety, and access.",
        "body": """Common challenges of ICT in education include limited internet connectivity, a shortage of devices, maintenance costs, lack of teacher training, and unequal access between communities.

Digital safety is another important concern. Students need guidance about privacy, cyberbullying, misinformation, strong passwords, and respectful online communication.

Schools can respond through planning, teacher development, technical support, accessible resources, and policies that protect learners. ICT programmes should be designed around the needs of the whole school community."""
    },
    {
        "title": "Digital Skills Every Student Should Develop",
        "category": "Digital Skills",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=1000",
        "excerpt": "Build essential skills for finding information, communicating online, creating digital content, and staying safe.",
        "body": """Digital skills help students use technology confidently, safely, and effectively. Important skills include searching for reliable information, evaluating sources, creating documents and presentations, communicating respectfully, and protecting personal information.

Students should also learn basic problem-solving, digital collaboration, and responsible use of online content. These skills are useful in education, work, and everyday life.

Digital literacy develops through practice. Teachers can create activities where students research a topic, compare sources, prepare a presentation, and discuss online safety."""
    },
    {
        "title": "The Future of ICT in Education",
        "category": "Future of Education",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=1000",
        "excerpt": "See how emerging technologies and changing teaching practices may shape the future of learning.",
        "body": """The future of ICT in education may include more personalised digital resources, improved accessibility tools, virtual laboratories, immersive learning experiences, and wider use of online collaboration.

New technologies will also bring questions about privacy, fairness, reliability, and the role of teachers. Schools will need to evaluate new tools carefully and make sure that technology improves learning for all students.

The future of education is not technology alone. Skilled teachers, supportive communities, strong learning design, and responsible digital policies will remain essential."""
    },
    {
        "title": "Frequently Asked Questions About ICT in Education",
        "category": "FAQs",
        "date": "December 21, 2026",
        "image": "https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1000",
        "excerpt": "Find clear answers to common questions about ICT, digital learning, educational technology, and classroom use.",
        "body": """What does ICT stand for? ICT stands for Information and Communication Technology.

What is ICT in education? It is the use of digital technologies and communication tools to support teaching, learning, research, and educational management.

Does ICT replace teachers? No. ICT is a support for teaching and learning; teachers remain central to guidance, explanation, feedback, and student support.

What are examples of ICT tools? Computers, tablets, projectors, the internet, educational software, digital libraries, and learning platforms are common examples.

Why is digital safety important? It helps students protect personal information, recognise risks, and communicate responsibly online."""
    }
]

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/")
def home():
    q = request.args.get("q", "").strip().lower()
    posts = POSTS
    if q:
        posts = [p for p in POSTS if q in (p["title"] + " " + p["category"] + " " + p["excerpt"] + " " + p["body"]).lower()]
    return render_template("index.html", posts=posts, query=q, POSTS=POSTS)

@app.route("/post/<int:post_id>", methods=["GET", "POST"])
def post_detail(post_id):
    if post_id < 1 or post_id > len(POSTS):
        abort(404)
    post = POSTS[post_id - 1]
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()
        if name and message:
            with get_db() as conn:
                conn.execute("INSERT INTO comments (post_id, name, message) VALUES (?, ?, ?)",
                             (post_id, name[:80], message[:1500]))
            flash("Your comment has been submitted.")
            return redirect(url_for("post_detail", post_id=post_id))
        flash("Please enter your name and comment.")
    with get_db() as conn:
        comments = conn.execute(
            "SELECT name, message, created_at FROM comments WHERE post_id=? ORDER BY id DESC",
            (post_id,)
        ).fetchall()
    return render_template("post.html", post=post, post_id=post_id, comments=comments)

@app.route("/about")
def about():
    return render_template("about.html")

init_db()

if __name__ == "__main__":
    app.run(debug=True)

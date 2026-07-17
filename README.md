# DevPrep — Developer Interview Practice App

A full-featured Django web application that helps you prepare for software developer, Python developer, and Django developer interviews — including Codility-style coding challenges.

---

## Features

- **5 Interview Tracks** — Python Developer, Django Developer, Software Developer, Algorithms & DSA, Codility Challenges
- **3 Question Types** — Multiple Choice, Written/Conceptual, Coding Challenges
- **Live Code Execution** — Write and run Python code directly in the browser
- **Smart Grading** — A+ through F grading scale with percentage scores
- **Strengths & Weaknesses** — Tracks your performance per topic across all sessions
- **Study Guide** — Browse all questions and model answers organized by topic
- **Progress Dashboard** — See your history, accuracy rate, and improvement areas
- **45+ Questions** — Covering Python fundamentals, OOP, Django ORM, REST, algorithms, BFS/DFS, and more

---

## Question Bank

| Track | Categories | Questions |
|-------|-----------|-----------|
| Python | Fundamentals, OOP, Data Structures | 17 |
| Django | Fundamentals, Auth & Security | 11 |
| Algorithms | Big O, Sorting, BFS/DFS, Data Structures | 5 |
| Codility | FizzBuzz, Two Sum, Missing Number, Valid Parentheses, Max Subarray, Binary Search | 7 |
| General | Git, REST, SOLID, Databases, Microservices | 5 |

---

## Tech Stack

- **Backend**: Django 4+ (Python 3)
- **Database**: SQLite (development) — switch to PostgreSQL for production
- **Frontend**: Vanilla HTML5, CSS3, JavaScript — no frameworks
- **Code Editor**: Textarea with JetBrains Mono font + live Python execution
- **Fonts**: Inter + JetBrains Mono (Google Fonts)

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/MSMITH71910/interview_prep_demo.git
cd interview_prep_demo
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install django
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Seed the question bank

```bash
python manage.py seed_questions
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open your browser at **http://127.0.0.1:8000**

---

## Pages

| URL | Description |
|-----|-------------|
| `/` | Dashboard — stats, tracks, categories, recent history |
| `/start/` | POST — starts a new practice session |
| `/quiz/<id>/` | Active quiz question |
| `/results/<id>/` | Session results with grade and answer review |
| `/study-guide/` | Browse all questions and model answers |
| `/admin/` | Django admin panel |
| `/run-code/` | POST API — executes Python code server-side |

---

## How Grading Works

| Score | Grade |
|-------|-------|
| 90%+ | A+ |
| 85–89% | A |
| 80–84% | A- |
| 77–79% | B+ |
| 73–76% | B |
| 70–72% | B- |
| 67–69% | C+ |
| 63–66% | C |
| 60–62% | C- |
| 55–59% | D |
| Below 55% | F |

**MCQ questions** are graded automatically. **Written and coding questions** use self-assessment — the model answer is revealed and you mark yourself correct or not.

---

## Project Structure

```
interview_prep/
├── manage.py
├── db.sqlite3
├── interview_prep/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/
│   ├── models.py           # Category, Question, PracticeSession, UserAnswer, CategoryProgress
│   ├── views.py            # Dashboard, quiz, results, code runner, study guide
│   ├── urls.py             # URL routing
│   ├── admin.py            # Django admin
│   └── management/
│       └── commands/
│           └── seed_questions.py  # 45+ question bank seeder
└── templates/
    ├── base.html           # Dark theme base layout + navbar
    └── core/
        ├── dashboard.html  # Home page with tracks, stats, history
        ├── quiz.html       # Question view (MCQ, written, coding)
        ├── results.html    # Grade, strengths/weaknesses, answer review
        └── study_guide.html # Browse all Q&A by topic
```

---

## Adding More Questions

Open `core/management/commands/seed_questions.py` and add entries to `QUESTION_BANK`. Then re-run:

```bash
python manage.py seed_questions
```

The seeder uses `get_or_create` so it won't duplicate existing questions.

---

## License

MIT — free to use, modify, and share.

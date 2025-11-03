# 7-Day Python + FastAPI Backend Interview Plan

> **Goal:** Master Python fundamentals and FastAPI to be interview-ready for backend engineering positions in 7 days.

---

## 📚 How to Use This Learning Plan

This study plan follows a **3-phase learning loop** for each day:

### **Phase 1: Learn** 📖

- Read and study the `learn.md` file in each day's folder
- Focus on understanding concepts, internal mechanics, and backend relevance
- Take notes on concepts that are new or need reinforcement
- Additionally - Take the topics being learnt here to a LLM of your choice and ask it to teach the topics.
- Keep asking it to go deeper into topics until you are satisfied.

### **Phase 2: Practice** 🛠️

- Navigate to the day's folder (e.g., `day1_control_flow/`)
- Run practice exercises using the `runner.py` script:
  ```bash
  cd day1_control_flow
  python3 runner.py        # Run all tasks
  python3 runner.py 1      # Run only task 1
  python3 runner.py 2      # Run only task 2
  ```
- Each practice function is in the `practice/` directory, organized by topic
- After solving, add your observations and improvements in the docstring comments

### **Phase 3: Interview Prep** 💼

- Review `interview_prep.md` for conceptual questions and coding challenges
- Practice answering questions out loud (simulate interview)
- Solve coding challenges without looking at solutions first
- Review your answers and identify gaps
- For knowledge based interviews take the topics to a LLM of your choice, Fire up the voice mode and tell it to ask questions and give feedback.

---

## 📁 Structure Overview

Each day follows this structure:

```
day{N}_{topic}/
├── learn.md              # Phase 1: Comprehensive learning notes
├── interview_prep.md     # Phase 3: Interview questions & challenges
├── runner.py             # Run practice exercises
├── practice/             # Phase 2: Practice code modules
│   ├── __init__.py
│   ├── module1.py
│   └── module2.py
└── [data files]          # CSV, JSON, etc. as needed
```

---

## 🗓️ 7-Day Roadmap

| Day       | Focus                   | Key Topics                                              |
| --------- | ----------------------- | ------------------------------------------------------- |
| **Day 1** | Python Core Refresher   | Control flow, data types, comprehensions, file handling |
| **Day 2** | Python Advanced + Async | Decorators, async/await, generators, design patterns    |
| **Day 3** | FastAPI Fundamentals    | Routes, Pydantic, DI, error handling                    |
| **Day 4** | Modularization + DB     | Routers, middleware, SQLModel, migrations               |
| **Day 5** | Auth & Caching          | JWT, bcrypt, Redis, rate limiting                       |
| **Day 6** | Testing + CI/CD         | pytest, Docker, logging, environment configs            |
| **Day 7** | Capstone + Interview    | Full project integration & mock interview               |

---

## 🚀 Quick Start

1. **Start with Day 1:**

   ```bash
   cd day1_control_flow
   cat learn.md              # Read learning materials
   python3 runner.py         # Run all practice tasks
   cat interview_prep.md     # Review interview questions
   ```

2. **For quick revision:**

   - Check `GLOSSARY.md` to find which day covers a specific topic
   - Navigate directly to the relevant day's `learn.md` or `interview_prep.md`

3. **Progress tracking:**
   - Complete all 3 phases for each day before moving to the next
   - Take breaks between days to let concepts sink in
   - Review previous days' `interview_prep.md` before starting new material

---

## 💡 Tips for Success

- **Don't skip practice:** The mini-projects are designed to reinforce concepts
- **Review interview prep daily:** Even 15 minutes of review helps retention
- **Take notes:** Add your own observations in practice function docstrings
- **Use the glossary:** When you need quick revision, `GLOSSARY.md` maps topics to days
- **Run code:** Don't just read—execute the practice exercises to see output

---

## 📖 Additional Resources

- Each day's `learn.md` includes backend relevance notes
- Practice functions include "Improvements" sections for deeper thinking
- Interview prep questions are designed to match real interview patterns

---

**Happy Learning! 🎓**

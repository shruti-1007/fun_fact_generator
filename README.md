# Nepal's Cultural Archive 🇳🇵

A simple Python CLI application for exploring cultural facts about different communities in Nepal.

## Features

- Browse facts by community.
- Browse facts by category.
- Generate random facts.
- Store and retrieve facts using SQLite.
- Automatically initialize and populate the database.
- Associate facts with multiple communities and categories.

## Communities

- Newar
- Tamang
- Tharu
- Rai

## Categories

- Festivals & Celebrations
- Traditions & Customs
- Food & Cuisine
- Languages & Literature
- Art, Architecture & Crafts
- Folklore & Stories
- Historical Heritage
- Music & Dance

## Tech Stack

- Python
- SQLite

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/shruti-1007/fun_fact_generator.git
cd fun_fact_generator
```

### 2. Run the application

```bash
python -m src.fun_facts.main
```

The database is initialized automatically when the application starts, so there is no need to create it manually.

## Project Structure

```text
fun_fact_generator/
│
├── data/
│
├── src/
│   └── fun_facts/
│       ├── main.py
│       └── database/
│           ├── connection.py
│           ├── initialize.py
│           ├── operations.py
│           ├── schema.sql
│           └── seed.py
│
├── tests/
│   └── test_database.py
│
├── .gitignore
└── README.md
```

## Future Plans

- Add more communities and cultural facts.
- Expand the cultural database with reliable references.
- Improve browsing, searching, and filtering.
- Include images and additional information about cultural entries.
- Allow users to contribute facts.
- Introduce fact verification and community review.
- Build a web-based interface.
- Explore ways to make the archive more accessible and useful to everyone.

---

A small project built while learning Python, SQLite, and database management, with plenty more to explore and build.
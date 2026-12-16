# Musayda (مساعدة)

A Flask website where people who need help can share their story. "Musayda" is Arabic for "help". Built as a final project by Mohammed Hijazi and Odai Almasri.

## Features

- Form to share a story (name, email, phone, story)
- Stories are saved in a local SQLite database
- Public page that lists the stories. It shows the name and story only, and keeps the email and phone private.

The charities page is still a placeholder.

## Run it

```bash
pip install -r requirements.txt
python musayda-project-master/app.py
```

Then open http://localhost:5555

The database file `musayda.db` is created on first use and is not committed.

## Built with

Python, Flask, Jinja2, SQLite, HTML, CSS

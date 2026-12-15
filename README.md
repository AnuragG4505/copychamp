
# CopyChamp

A small CRUD API for managing campaigns (a name plus a due date),
built with FastAPI, SQLModel and SQLite.

**Why I built it:** 
I build this CRUD app for learning how to use fastapi. 
## Setup
```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```
fastapi dev main.py
```
Then open http://127.0.0.1:8000/docs to try every route.
The SQLite file `database.db` is created on first run.

## Routes
| Method | Path | What it does |
|---|---|---|
| GET | / | hello world check |
| GET | /campaigns | list all campaigns |
| GET | /campaigns/{id} | get one campaign |
| POST | /campaigns/create | create a campaign |
| PUT | /campaign/{id} | update a campaign |
| DELETE | /campaign/{id} | delete a campaign |

## Data model
`campaign`: campaign_id (primary key), name, due_date, created_date

## Next steps
- Make route names consistent (/campaigns vs /campaign)
- Rename the custom `Response` class so it doesn't shadow FastAPI's
- Fix variable typos (sqllite_file_name, squlite_url)
EOF
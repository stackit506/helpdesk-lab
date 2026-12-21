# Campus Computer Lab Help Desk
CS-117 open-ended lab. All data is fictional.

## Files
- `index.html`, `style.css`: help desk web page
- `devices_raw.csv`, `devices_clean.csv`, `helpdesk.db`: device records
- `queries.sql`: three staff questions
- `backup_estimator.py`: backup size, fit and time estimate
- `report.md`: design, evidence, tests and cloud plan

## Run
    python -m http.server 8000      # then open http://localhost:8000
    python backup_estimator.py

Open `helpdesk.db` in DB Browser for SQLite and run `queries.sql` in the Execute SQL tab.

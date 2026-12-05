# Study Session Tracker — Review 3

Megha Patel / IS218. Local integrated build prepared with ChatGPT. Updated Mac walkthrough and classmate review are pending.

## Start on a Mac

Open Terminal inside this repository folder, then run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5051. Create a synthetic account with a 12-character-or-longer password, sign in, save IS218 / 45 minutes / a past date, sign out, stop with Control+C, restart with python app.py, sign in, and reopen the saved record from My sessions. Do not submit the password or database to GitHub.

## Automated checks

```bash
python -m pytest -q
```

41 checks passed. See [Review 3 check results](REVIEW-3-CHECKS.md).

## Architecture and limits

Browser -> Flask routes and Flask-Login -> validation / StudyRepository -> SQLite. CSRFProtect guards POST requests. Werkzeug hashes passwords. Queries bind SQL parameters and filter by the authenticated owner. SQLite and a generated secret are kept under instance/, ignored by Git. Synthetic testing only.

This is a local class prototype. No rate limiting, recovery/email service, or production deployment is claimed. Public hosting requires HTTPS, secure-cookie configuration, operational hardening, and review. Use Account to update your display name or password. A password change ends earlier logins. GitHub Pages serves index.html research documentation; it cannot run app.py.

Date handling uses the server's local calendar date for completed sessions. Timezone-aware history is future work. Startup adds a submission ID column and unique index to existing Review 2 databases while retaining existing records.

Research: index.html. Same evolving project record: SPEC.md. Pattern comparison: PATTERN-EXPERIMENT.md. Real peer task: REVIEW-TASK.md.

## Review 4 handoff

Use two test accounts and fake data. With the first account, save a 25-minute IS218 session. Note its record number. Sign out, sign back in, and open that number from My sessions. Change the display name and password in Account, then sign in with the new password and reopen the record. Sign in as the second account and confirm that its list excludes the first account's record.

Use Python 3.12 for the same setup as CI. Run `python -m pytest -q` before your walkthrough. See [handoff and review evidence](REVIEW-4-CHECKS.md) and [GitHub Actions](https://github.com/mp2395/is218-creative-project/actions).

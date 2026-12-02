# Study Session Tracker — Integrated Build

**Changed:** Added account settings, expiring login sessions, and a unique submission ID. SQLite enforces one record for each account and submission ID. A new form allows a separate entry with the same study details.

| Check | Observed result |
| --- | --- |
| Sign out, restart, and sign back in | The original account reopened its saved session and saw it in the dashboard. |
| Wrong password | Login returned HTTP 400 and the dashboard redirected to sign-in. |
| Second account | Its dashboard excluded the first user's entry, and a direct record URL returned HTTP 404. |
| Expired session | With the test session lifetime forced to expire, private history redirected to sign-in and the stale save form was rejected. The original record remained after sign-in. |
| Same save sent twice | Both requests opened the same record. History showed one entry. A new form created a new entry. |
| Account settings | Changing the display name worked. A wrong current password was rejected. The old password and old session stopped working after a password change. The new login reopened the saved entry. |

**Test command:** `python -m pytest -q` — 41 passed. See [test output](evidence/review-3-pytest.txt) and [test source](tests/test_tracker.py).

**Design and AI:** ChatGPT assisted with implementation and test drafting. In the repository-versus-function trial, both approaches returned the owner's record and excluded records the requester could not access. The repository was kept because save, list, and detail operations share one SQLite boundary. The trial checks behavior on shared fixtures.

**Next:** Run the updated app on the Mac and have a classmate save a session, sign out, sign back in, reopen the session, and update the account. Record observations after that walkthrough.

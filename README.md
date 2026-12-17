# Letter & Ledger

**The letter of the law, checked against the ledger, with proof.**

Letter & Ledger is an AI assistant for compliance analysts. It answers questions using two sources: policy documents and laws (the *letter*), and the institution's data (the *ledger*). Every answer shows its proof: the exact article cited, the version valid on the date asked, and the SQL query that was run.

## Important notice

- **Demo Financial Institution (DFI) is fictional.** Its policies are written for this project and its data is generated. Any resemblance to a real institution or person is coincidental.
- The project also uses **public Tunisian finance laws** (official texts). The original files are not included in this repository; a list of sources will be provided.
- Answers are **for information only. This is not legal or tax advice.** The binding text is the one published in the Official Journal.
- This project is not affiliated with any government body or financial institution.

## Status

Phase 0 — Foundations (in progress).

## Planned stack

Python 3.12, FastAPI, PostgreSQL 18 + pgvector, React + TypeScript, Docker, GitHub Actions.
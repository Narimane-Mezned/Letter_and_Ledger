# ADR 0001: Modular monolith with a single PostgreSQL database

- Status: accepted
- Date: 2026-12-12

## Context

Letter & Ledger is built by one developer. It needs an API that answers users, background processing of long documents, relational data with strong integrity, vector search, keyword search in Arabic, French and English, laws with dated versions, a job queue and a tamper-evident audit log. The data is small (about 20,000 text chunks) and all of it is fictional or public.

## Options considered

1. Microservices with separate databases (relational, vector, search engine, message broker).
2. A modular monolith with one PostgreSQL database and extensions.
3. Serverless functions with managed services.

## Decision

Option 2. One codebase with strict layers (api, application, domain, infrastructure), started as two processes: the API and the ingestion worker. One PostgreSQL 18 database with pgvector holds all data, the job queue and the audit log.

## Consequences

- Positive: one deployment; transactions across modules (a document and its job are saved together); one security model (Row-Level Security applies to vectors too); fewer services to operate.
- Negative: all modules scale together; the database is a single point of failure, handled with backups and tested restores; vector search is slower than specialised engines at very large scale.

## Revisit when

- More than one team works on the code, or one module needs very different scaling.
- More than 5 to 10 million chunks, or search stays slow after tuning.

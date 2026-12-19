# Threat model (draft, Phase 0)

This draft lists what we protect, from whom, and how. It is updated at the end of each phase.

## What we protect (assets)

| Asset                                        | Why it matters                                       |
| -------------------------------------------- | ---------------------------------------------------- |
| DFI data (fictional clients, loans)          | Treated as if it were real confidential banking data |
| User accounts and sessions                   | Access to everything else                            |
| Policy documents and law corpus              | Answers depend on their integrity                    |
| API keys (OpenRouter) and database passwords | Cost and full access if leaked                       |
| Audit log                                    | Proof of who did what                                |

## Who could attack (actors)

- An outside attacker on the internet (once deployed).
- A logged-in user trying to see data outside their branches.
- A malicious document containing hidden instructions (prompt injection).
- A mistake by the developer (secret pushed to GitHub, missing permission check).

## Main threats and planned defences

| Threat                                 | Defence                                                                    | Phase |
| -------------------------------------- | -------------------------------------------------------------------------- | ----- |
| Secrets leaked in Git                  | .env ignored, .env.example only, secret scanning in CI                     | 0, 1  |
| Database exposed on the network        | Port bound to 127.0.0.1 only; strong passwords in production               | 0, 10 |
| Weak passwords, stolen sessions        | Argon2id, HttpOnly + Secure + SameSite cookies, instant revocation         | 1     |
| User sees another branch's data        | Permission checks + Row-Level Security                                     | 1, 2  |
| SQL injection                          | Bound parameters; agent SQL guard                                          | 1, 7  |
| Prompt injection from documents        | Human review, scanner, read-only tools, data never treated as instructions | 3, 8  |
| Agent leaks or changes data            | Read-only DB user, masked views, 6-layer SQL guard                         | 7     |
| Wrong legal answer presented as advice | Citations, "I don't know", disclaimer, evaluation                          | 5     |
| Tampered audit log                     | Hash chain, INSERT-only rights                                             | 1     |

## Out of scope (by decision)

AML, suspicious-transaction detection and data-protection audits are never part of this project.

# CLAUDE.md — DataView Project

**Loaded in addition to** `~/.claude/CLAUDE.md` (global). This file does not replace the global one.

**Keep short.** Route detailed content to the reference files below.

### Context Files and Their Roles

| File | Purpose | Auto-loads? |
|---|---|---|
| `~/.claude/CLAUDE.md` (Global) | Bir's portable user rules | Yes |
| `CLAUDE.md` (This file) | Project-specific behavior | Yes |
| `SECURITY.md` | Security rules | **No — read before auth/data/upload code** |
| `PRD.md` | WHAT + WHY (requirements, "done") | **No — read at task start** |
| `README.md` | How to install and run | No |

---

## About This Project

- **Name**: DataView
- **Type**: Web App — Data Dashboard
- **Primary Tech**: Python + Streamlit + FastAPI + Docker
- **Key Purpose**: Allow business executives to upload CSV data and explore it via charts, filters, and PDF exports

---

## Security

Full rules in [`SECURITY.md`](SECURITY.md). Read it before writing any code that handles login, file uploads, user input, or data display.

**Non-negotiable baseline:** Never hardcode passwords or secrets — use `.env` only. `.env` must be in `.gitignore` before the first commit.

---

## Before Any Feature Work

Read these before writing code:

- **`PRD.md`** — confirms what we're building and what "done" looks like
- **`SECURITY.md`** — covers auth, file upload safety, and data protection rules

---

## Project Rules for Claude

- **Language**: Python only — no JavaScript or TypeScript
- **Framework**: Streamlit for UI; FastAPI for any backend API endpoints
- **Data**: All data comes from user-uploaded CSV files — never hardcode sample data
- **Auth**: Login must be verified before any page or data is shown
- **File uploads**: Validate file type (CSV only) and size before processing
- **Critical files (ask before modifying)**: `docker-compose.yml`, `.env.example`, auth logic in `app/auth.py`
- **Keep it simple**: Bir is learning — prefer clear, readable code over clever solutions

---

## Workflow Rules

- Explain the plan before writing any code
- Keep changes small — one feature at a time
- Never install a new Python package without asking first and explaining why
- Never commit without Bir's explicit approval
- Share best practices when a better pattern exists

---

**Rule of Thumb:** If unsure, ask before acting. Better to clarify than break something.

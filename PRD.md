# PRD — DataView

**Last Updated**: 2026-04-27
**Maintained By**: Bir
**Status**: Planning

---

## Project Overview

**DataView**

A web-based dashboard that lets business executives upload company data as a CSV file and explore it through charts, filters, and PDF exports.

Built for non-technical users who need to quickly understand data trends without writing code or using complex tools.

---

## Problem Statement

Business executives need to review company data (sales, headcount, revenue, etc.) without relying on engineers. Current workflow requires manual spreadsheet work or waiting for reports. DataView solves this by providing a self-service dashboard anyone can use.

---

## Target User

- **Who**: Business executives (non-technical)
- **What they need**: Quick, visual understanding of company data
- **Current workflow**: Receive spreadsheets by email, open in Excel, manually create charts

---

## Core Features (v1)

1. **Login Authentication** — Username/password login to protect access to company data
2. **CSV Upload** — Upload a CSV file to load data into the dashboard
3. **Charts and Tables** — Auto-generate bar charts, line charts, and data tables from the CSV
4. **Date and Category Filters** — Filter the displayed data by date range or column value
5. **PDF Export** — Export the current view (charts + filtered data) as a PDF report

---

## Out of Scope (v1)

- Real-time database or API connections
- Role-based access control (multiple user types)
- Cloud hosting — local Docker only for now
- Scheduled report emails
- Multiple file uploads at once

---

## Success Metrics

- [ ] Executive can log in within 30 seconds
- [ ] CSV file uploads and renders a chart in under 10 seconds
- [ ] Filters update the view without a full page reload
- [ ] PDF export produces a readable, formatted report
- [ ] Zero hardcoded credentials or secrets in the codebase
- [ ] Docker build succeeds from a clean clone

---

## Tech Stack

- **Frontend**: Streamlit (Python-based UI — no JavaScript needed)
- **Backend**: FastAPI (Python)
- **Data Processing**: Pandas
- **Charts**: Plotly
- **Authentication**: Username/password with bcrypt password hashing
- **Data Source**: CSV file upload
- **Hosting**: Docker (local)
- **Language**: Python 3.11+

---

## Key File Locations

```
Entry Point:      app/main.py
Auth Logic:       app/auth.py
Data Processing:  app/data.py
Charts:           app/charts.py
PDF Export:       app/export.py
Config:           .env.example, docker-compose.yml
Dependencies:     requirements.txt
```

---

## Build & Development Commands

```bash
# Build and start with Docker
docker-compose up --build

# Access the app
open http://localhost:8501

# Stop the app
docker-compose down

# View logs
docker-compose logs -f

# Run locally without Docker (dev only)
pip install -r requirements.txt
streamlit run app/main.py
```

---

## Critical Setup Steps

1. Copy `.env.example` to `.env` and set `ADMIN_USERNAME` and `ADMIN_PASSWORD_HASH`
2. Generate a bcrypt hash for your password (instructions in README.md)
3. Run `docker-compose up --build` to start the app
4. Open `http://localhost:8501` in your browser
5. Log in and upload a CSV file to begin

---

## Done When (Launch Checklist)

- [ ] Login page works — wrong credentials are rejected
- [ ] CSV upload renders charts and a data table
- [ ] Date and category filters work correctly
- [ ] PDF export downloads a formatted report
- [ ] No hardcoded credentials anywhere in the code
- [ ] `.env` is in `.gitignore`
- [ ] Docker build succeeds from a clean clone
- [ ] README is complete and accurate

---

## Secure Coding Principles (MANDATORY)

All code MUST follow the rules in `SECURITY.md`. Key highlights for this project:

- Never hardcode passwords or API keys — use `.env` only
- Validate CSV file type and size before processing
- Hash all passwords with bcrypt — never store plaintext
- Never log usernames, passwords, or file contents

---

**Quick Reference**: Use this PRD when you're unsure what to build next or whether a feature is in scope for v1.

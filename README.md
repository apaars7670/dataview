# DataView

A web dashboard for business executives to upload company CSV data and explore it through charts, filters, and PDF exports.

Built with Python, Streamlit, and Docker — runs entirely on your local machine.

---

## Quick Start

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- A CSV file with company data ready to upload

### Installation

```bash
# 1. Go to the project folder
cd "/Users/apaars/Documents/Dev/project 1"

# 2. Set up your login credentials
cp .env.example .env
# Open .env in a text editor and set your username and password hash

# 3. Build and start the app
docker-compose up --build
```

**The app is now running!** Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## How to Use

1. Open [http://localhost:8501](http://localhost:8501) in your browser
2. Log in with the credentials you set in `.env`
3. Upload a CSV file using the upload button
4. Explore the auto-generated charts and data table
5. Use the filters to narrow down data by date or category
6. Click **Export PDF** to download a formatted report

---

## Available Commands

```bash
# Start the app
docker-compose up --build

# Stop the app
docker-compose down

# View live logs
docker-compose logs -f

# Rebuild after code changes
docker-compose up --build
```

---

## Project Structure

```
project 1/
├── app/
│   ├── main.py          # Streamlit entry point — the main dashboard
│   ├── auth.py          # Login authentication logic
│   ├── data.py          # CSV loading and processing with Pandas
│   ├── charts.py        # Chart generation with Plotly
│   └── export.py        # PDF export functionality
├── .env.example         # Template for environment variables
├── .env                 # Your local config — NEVER commit this file
├── docker-compose.yml   # Docker setup
├── requirements.txt     # Python package dependencies
├── Dockerfile           # Docker image definition
├── PRD.md               # Project requirements and scope
├── SECURITY.md          # Security rules for this project
└── README.md            # This file
```

---

## Environment Variables

Copy `.env.example` to `.env` and fill in your values. **Never commit `.env` to git — it contains your password.**

```
ADMIN_USERNAME=your_username
ADMIN_PASSWORD_HASH=your_bcrypt_hashed_password
```

**How to generate a bcrypt password hash:**

```bash
python -c "import bcrypt; print(bcrypt.hashpw(b'yourpassword', bcrypt.gensalt()).decode())"
```

Replace `yourpassword` with your actual password. Copy the output into `.env`.

---

## Troubleshooting

**"Port already in use"**
- Run `docker-compose down` then `docker-compose up --build` again
- Or change `8501` to another port in `docker-compose.yml`

**"Cannot connect to Docker daemon"**
- Make sure Docker Desktop is open and fully started

**"CSV not loading correctly"**
- Check the file is a valid `.csv` format (not `.xlsx`)
- Make sure the first row contains column headers

**"Login not working"**
- Check `.env` has the correct `ADMIN_USERNAME` and `ADMIN_PASSWORD_HASH`
- Re-generate the bcrypt hash if needed (see above)

---

## License

Private project — not for redistribution.

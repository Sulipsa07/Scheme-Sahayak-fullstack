# Scheme Sahayak — Full Stack Version 🇮🇳

A complete 3-tier web application: **React frontend → FastAPI backend → SQLite database**.

This is the "real" architecture version — instead of one Streamlit script doing
everything, the frontend and backend are separate services that talk to each
other over a REST API, exactly like production web apps are structured.

## Architecture

```
┌─────────────────┐         HTTP requests        ┌──────────────────┐        ┌──────────────┐
│  React Frontend  │  ────────────────────────>   │  FastAPI Backend  │ ───>  │ SQLite Database│
│  (index.html)    │  <────────────────────────   │  (main.py)        │ <───  │ (schemes.db)   │
└─────────────────┘         JSON responses         └──────────────────┘        └──────────────┘
   Port: opened as              Port: 8000
   a local file                 (localhost:8000)
```

- **Frontend**: React (loaded via CDN, no npm/build step required — just open the HTML file)
- **Backend**: FastAPI (Python) — exposes a REST API
- **Database**: SQLite — a real relational database, stored in a single file

## Project Structure

```
scheme_sahayak_fullstack/
├── backend/
│   ├── main.py          # FastAPI app + API endpoints
│   ├── models.py        # Database table definition (SQLAlchemy ORM)
│   ├── database.py      # Database connection setup
│   ├── seed_data.py     # Loads schemes.csv into the database
│   ├── schemes.csv      # Source data (~20 real government schemes)
│   └── requirements.txt
└── frontend/
    └── index.html       # React app (form + results display)
```

## Setup — Step by Step

### 1. Set up the backend

Open a terminal in the `backend` folder:

```bash
cd backend
pip install -r requirements.txt
```

If you hit the same Python version issue as before (very new Python
versions sometimes lack pre-built packages), use Python 3.12 like last time:

```bash
py -3.12 -m pip install -r requirements.txt
```

### 2. Load the data into the database

This reads `schemes.csv` and creates `schemes.db` (the actual database file):

```bash
python seed_data.py
```
(or `py -3.12 seed_data.py` if using a specific version)

You should see: `Seeded 20 schemes into the database.`

### 3. Start the backend server

```bash
uvicorn main:app --reload
```
(or `py -3.12 -m uvicorn main:app --reload`)

You should see something like:
```
Uvicorn running on http://127.0.0.1:8000
```

**Keep this terminal window open** — the server needs to keep running.

### 4. Test the backend is working

Open your browser and go to:
```
http://localhost:8000/api/health
```
You should see: `{"status":"ok","message":"Scheme Sahayak API is running"}`

You can also explore the auto-generated API documentation at:
```
http://localhost:8000/docs
```
(FastAPI creates this automatically — it's a nice thing to show in an interview!)

### 5. Open the frontend

Just double-click `frontend/index.html` to open it in your browser
(or right-click → Open with → your browser).

Fill in the form and click "Find my schemes" — it will call your backend
API and show real results from the database.

**Important:** Keep the backend server (Step 3) running in its terminal
while you use the frontend — the frontend needs it to answer requests.

## How the pieces talk to each other

1. You fill the form in the browser (React frontend).
2. React sends your answers as JSON to `http://localhost:8000/api/match`.
3. FastAPI receives it, builds a database query using SQLAlchemy.
4. SQLite runs the query and returns matching rows.
5. FastAPI sends the results back as JSON.
6. React displays them as cards on the page.

This request → backend → database → response cycle is exactly how real
websites like Naukri or Amazon work under the hood, just at a much smaller
scale.

## Updating the schemes data

Edit `backend/schemes.csv` to add/change schemes, then re-run:
```bash
python seed_data.py
```
This refreshes the database with your changes.

## Deploying this for free (to get a live link for your resume)

- **Backend**: Deploy on [Render.com](https://render.com) (free tier) — connect your GitHub repo, set the start command to `uvicorn main:app --host 0.0.0.0 --port 10000`.
- **Frontend**: Deploy on [Netlify](https://netlify.com) or [Vercel](https://vercel.com) — just drag and drop the `frontend` folder.
- Update the `API_BASE` constant in `index.html` to point to your deployed backend's URL instead of `localhost:8000`.

## What to say about this project in interviews

- "I built a 3-tier architecture — React frontend, FastAPI REST backend, and a SQLite database — to separate concerns the way production systems do."
- "The backend exposes REST endpoints (`/api/match`, `/api/schemes`) documented automatically via FastAPI's OpenAPI/Swagger docs."
- "I used SQLAlchemy as an ORM so the database logic is decoupled from raw SQL, making it easy to swap SQLite for PostgreSQL later."
- **Good "what I'd improve" answer:** "Next I'd add user authentication so people can save their profile, and move the database to PostgreSQL for production use."

## Disclaimer

This tool provides general guidance only. Users should verify scheme
eligibility on the official government website before applying.

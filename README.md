# Vintage Creative Portfolio Web Application

A premium, vintage-themed creative portfolio web application built for Avery Davis. The application is designed following the **Model-View-Controller (MVC)** architectural pattern, utilizing Python/Flask for the backend, an SQLite database for storing contact messages, and vanilla HTML/CSS/JS for the responsive user interface.

## Design Aesthetic
The application features a curated vintage design palette based on muted greens (sage, olive), soft roses, aged paper/parchment textures, and charcoal typography. 
- **Home Page**: Styled to reflect a high-end vintage botanical art print, featuring customized typography, vertical layouts, and overlapping flower illustrations.
- **Inner Pages**: A clean layout containing semi-transparent parchment paper layers for optimal legibility.

## Project Architecture (MVC)
- **Model (`models.py`)**: Manages the SQLite database (`database.db`) connection, handles initialization, and maps the `Contact` class to SQL queries (`schema.sql`).
- **View (`templates/` and `frontend/`)**: Renders Jinja2 HTML templates supported by custom CSS layout systems and AJAX-based JavaScript execution.
- **Controller (`app.py`)**: Establishes routes for the web pages and defines the `/api/contact` REST API endpoint to validate and process requests.

---

## File Structure
```
d:/Antigravity/
├── app.py                     # Controller (Flask app & API routing)
├── models.py                  # Model (SQLite operations & Contact class)
├── schema.sql                 # SQL commands for initializing the DB
├── requirements.txt           # Python library requirements
├── README.md                  # Project manual and details
├── .gitignore                 # Excluded directories (venv, database.db, caches)
├── templates/                 # Views (HTML Pages)
│   ├── base.html              # Shell layout with head metadata & navigation
│   ├── home.html              # Custom vintage-art homepage layout
│   ├── about.html             # Bio & philosophy page
│   ├── projects.html          # Grid display of visual cards
│   ├── skills.html            # Core capabilities visual meters
│   ├── certification.html     # Credentials & badges list
│   ├── achievements.html      # Chronological timeline milestones
│   └── contact.html           # Asynchronous submission form
└── frontend/                  # Static assets
    ├── css/
    │   └── style.css          # Design system stylesheet
    ├── js/
    │   └── main.js            # Frontend contact validation & AJAX handler
    └── images/
        ├── rose.png           # Vintage rose botanical illustration
        └── background.png     # Distressed vintage paper texture
```

---

## Setup and Installation

### Prerequisites
Make sure you have `Python` (version 3.10+) and `uv` installed on your machine.

### Installation Steps

1. **Clone the project** (or open the project directory in your terminal):
   ```bash
   cd d:\Antigravity
   ```

2. **Initialize the Virtual Environment**:
   We use the ultra-fast Python package manager `uv` to configure the environment:
   ```bash
   uv venv
   ```
   This creates a `.venv` directory.

3. **Activate the Environment**:
   - **Windows (PowerShell)**:
     ```powershell
     .venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source .venv/bin/activate
     ```

4. **Install Dependencies**:
   Install the required libraries listed in `requirements.txt`:
   ```bash
   uv pip install -r requirements.txt
   ```

5. **Run the Application**:
   Start the local Flask development server:
   ```bash
   python app.py
   ```
   The application will start, initialize the SQLite database automatically (`database.db`), and serve pages at [http://127.0.0.1:5000/](http://127.0.0.1:5000/).

---

## REST API Details

### Submit Contact Form
- **Endpoint**: `/api/contact`
- **Method**: `POST`
- **Headers**: `Content-Type: application/json`
- **Request Body**:
  ```json
  {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "subject": "Collaboration Project",
    "message": "Hi Avery, I would love to collaborate on a design brand project."
  }
  ```
- **Responses**:
  - `201 Created` (Success):
    ```json
    { "success": "Thank you! Your message has been received." }
    ```
  - `400 Bad Request` (Missing fields or invalid email):
    ```json
    { "error": "All fields are required." }
    ```
  - `500 Internal Server Error` (Database issues):
    ```json
    { "error": "Database error: <error details>" }
    ```

---

## Deployment to Render

You can easily host this application on [Render](https://render.com).

### Important Note on SQLite Persistence
> [!WARNING]
> Render's default free tier instances use an **ephemeral filesystem**. This means that any data stored in `database.db` (SQLite) will be reset whenever your application redeploys or restarts.
> 
> **To make your contact data permanent, choose one of these options:**
> 1. **Persistent Disk (Paid Tier)**: Attach a persistent disk mount on Render and configure `DATABASE_PATH` in `models.py` to point to `/var/data/database.db`.
> 2. **PostgreSQL Migration**: Modify `models.py` to connect to a free Render PostgreSQL instance using SQL or SQLAlchemy.

---

### Option A: Automatic Deployment (Blueprints)
1. Commit all your code (including the newly created `render.yaml`) and push it to your GitHub repository.
2. Log in to the [Render Dashboard](https://dashboard.render.com).
3. Click **New +** at the top right and select **Blueprint**.
4. Connect your GitHub account and select this repository.
5. Review the service configuration loaded from `render.yaml` and click **Approve / Deploy**.

---

### Option B: Manual Deployment
If you prefer configuring it manually in the Render dashboard:
1. Push your code to GitHub.
2. In the Render Dashboard, click **New +** and select **Web Service**.
3. Connect your repository.
4. Configure the following settings during creation:
   - **Language/Runtime**: `Python`
   - **Branch**: `main` (or your default branch)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Click **Create Web Service**.


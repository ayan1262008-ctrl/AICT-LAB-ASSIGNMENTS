# Gym Management System

A beginner-friendly Gym Management System website built with Python Flask, HTML, Jinja2 templates, and CSS.

## Features
- Home page with a welcome message and gym highlights
- About Us page with gym mission, team, and facilities information
- Membership page with Basic, Standard, and Premium plans
- Flask routes and dynamic content rendered with Jinja2
- Website screenshots included in the `screenshots` folder

## Project structure
```text
Gym_Management_System/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   └── membership.html
├── static/
│   └── style.css
└── screenshots/
    ├── index.png
    ├── about.png
    └── membership.png
```

## Run on Windows (VS Code / Terminal)
1. Install Python 3 if it is not already installed.
2. Open this project folder in VS Code.
3. Open Terminal in VS Code.
4. (Recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   ```
5. Activate it on Windows:
   ```bash
   venv\Scripts\activate
   ```
6. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```
7. Start the website:
   ```bash
   python app.py
   ```
8. Open this address in your browser:
   `http://127.0.0.1:5000/`

## Website pages
- Home: `http://127.0.0.1:5000/`
- About Us: `http://127.0.0.1:5000/about`
- Membership: `http://127.0.0.1:5000/membership`

## Upload to GitHub
1. Extract the ZIP file on your laptop.
2. Open GitHub and create a new repository.
3. Open the repository and choose **Add file → Upload files**.
4. Upload the contents inside the `Gym_Management_System` folder (including `app.py`, `templates`, `static`, `screenshots`, `README.md`, and `requirements.txt`).
5. Commit the changes.

**Important:** GitHub is suitable for storing and sharing this Flask project. GitHub Pages does not run Python/Flask applications; to make the live Flask website publicly accessible, deploy it to a Python hosting service.

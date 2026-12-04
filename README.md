# Kunti Sarki | Portfolio

A responsive personal portfolio for a Data Science and Machine Learning student, built as a real Django project and deployed on Render.

**Live site:** https://kunti-sarki.onrender.com

![Portfolio preview](git.png)

## About this project

I built this site to present my work as a Data Scientist in one place: who I am, what I can do, the projects I have built, and how to reach me. It is a single-page site with a custom design (no CSS framework), a mobile menu, and a layout that adapts from phones to wide desktops.

## Sections

| Section | What it shows |
|---|---|
| Home | Introduction, role, key stats, availability for internships |
| About | Background and what I am looking for, with a quick-facts card |
| Skills | Machine learning, Python, data tools and web development |
| Projects | Applied ML and full-stack projects as cards |
| Education | Education, training and certificates in three columns |
| Contact | Ways to get in touch |

## Tech stack

- **Backend:** Python 3, Django 5.0
- **Frontend:** HTML5, custom CSS (Grid, Flexbox, CSS variables, media queries), vanilla JavaScript
- **Static files:** Whitenoise
- **Server:** Gunicorn
- **Config and secrets:** python-dotenv (`.env`)
- **Hosting:** Render.com

## Project structure

```
kunti-portfolio/
├── manage.py
├── config/                      # Django project: settings, urls, wsgi
├── portfolio/                   # the app
│   ├── views.py
│   ├── urls.py
│   ├── templates/portfolio/
│   │   └── index.html
│   └── static/portfolio/
│       ├── css/style.css
│       ├── js/main.js
│       ├── certificates/        # certificate images
│       └── photo.jpg
├── requirements.txt
├── Procfile                     # start command for Render
├── build.sh                     # build command for Render
├── .env.example                 # sample environment variables
└── .gitignore
```

## Run it locally

You need Python 3.10 or newer.

```bash
# 1. Go into the project folder (the one containing manage.py)
cd kunti-portfolio

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your .env file from the example
cp .env.example .env              # Windows: copy .env.example .env

# 5. Run migrations and start the server
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000. With `DEBUG=True` in your `.env`, the portfolio should load.

### Environment variables

| Variable | Local value | Production value |
|---|---|---|
| `SECRET_KEY` | any random string | a new, different random string |
| `DEBUG` | `True` | `False` |
| `ALLOWED_HOSTS` | `127.0.0.1,localhost` | `your-app-name.onrender.com` |

Never commit `.env`. It is listed in `.gitignore` on purpose.

## Deploy on Render

1. Push this repository to GitHub.
2. On https://render.com, choose **New +**, then **Web Service**, and pick this repository.
3. Use these settings:

   | Setting | Value |
   |---|---|
   | Root Directory | `kunti-portfolio` (only needed because the project sits in a subfolder of the repo) |
   | Build Command | `bash build.sh` |
   | Start Command | `gunicorn config.wsgi:application` |
   | Name | your choice. It becomes `<name>.onrender.com` |

4. Under **Environment**, add `SECRET_KEY`, `DEBUG=False` and `ALLOWED_HOSTS`. Render never reads your local `.env`.
5. Click **Create Web Service**. `build.sh` installs dependencies, collects static files and runs migrations, then Gunicorn starts the app.

### Troubleshooting

| Error | Cause and fix |
|---|---|
| `Could not open requirements file` | Root Directory is not set to `kunti-portfolio`. |
| `No module named 'portfolio_project'` (or any wrong name) | The Start Command names the wrong settings folder. Use `config.wsgi:application`. |
| `$: command not found` | A stray `$` was pasted into the Start Command. Remove it. |
| CSS or images missing in production | Check that `build.sh` runs `collectstatic` and that Whitenoise is in `MIDDLEWARE`. |
| Changes not showing locally | Browser cache. Hard reload with `Ctrl+Shift+R`, or test in a private window. |

The free Render plan sleeps after a period of inactivity, so the first visit after a while can take about 30 seconds to load.

## Customising

- **Text and sections:** edit `portfolio/templates/portfolio/index.html`.
- **Colours and layout:** edit the CSS variables at the top of `portfolio/static/portfolio/css/style.css`.
- **Photo:** replace `portfolio/static/portfolio/photo.jpg`.
- **Certificates:** add images to `portfolio/static/portfolio/certificates/` and reference them in the Education section.

## Author

**Kunti Sarki**, Data Science and ML student, graduating 2026.

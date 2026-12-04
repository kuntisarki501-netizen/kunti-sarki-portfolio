# Kunti Sarki — Portfolio (Django)

A single-page portfolio built as a real Django project, following the deployment
checklist for Render.com: `.gitignore`, `staticfiles` via **whitenoise**,
`requirements.txt`, **gunicorn**, a Render account + GitHub repo, and
`python-dotenv` + `.env` for secrets.

## Project structure

```
kunti-portfolio/
├── manage.py
├── config/                # Django project (settings, urls, wsgi)
├── portfolio/              # the app
│   ├── views.py
│   ├── urls.py
│   ├── templates/portfolio/index.html
│   └── static/portfolio/{css,js}
├── requirements.txt
├── .gitignore
├── .env                    # local only — never commit
├── .env.example
├── Procfile                 # gunicorn start command for Render
└── build.sh                  # Render build command
```

## 1. Run it locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000 — the portfolio should load with `DEBUG=True`
(set in the included `.env`).

## 2. Add your photo

Drop your photo at `portfolio/static/portfolio/img/your-photo.jpg`, then in
`portfolio/templates/portfolio/index.html` replace the empty `.avatar-frame`
placeholder (look for the HTML comment) with:

```html
<img src="{% static 'portfolio/img/your-photo.jpg' %}" alt="Kunti Sarki"
     style="width:100%;height:100%;object-fit:cover;border-radius:26px;">
```

## 3. Push to GitHub

```bash
git init
git add .
git commit -m "Initial portfolio"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

`.env` will **not** be pushed (it's in `.gitignore`) — that's intentional,
your secret key should never be committed.

## 4. Deploy on Render.com

1. Create a free account at https://render.com and connect your GitHub account.
2. **New +** → **Web Service** → pick this repository.
3. Settings:
   - **Build Command:** `bash build.sh`
   - **Start Command:** `gunicorn config.wsgi:application`
   - **Environment:** Python 3
4. Add environment variables under the service's **Environment** tab (this
   replaces your local `.env` — Render never sees that file):
   - `SECRET_KEY` — generate a new random string (don't reuse the local one)
   - `DEBUG` = `False`
   - `ALLOWED_HOSTS` = `your-app-name.onrender.com`
5. Click **Create Web Service**. Render will run `build.sh` (installs
   dependencies, runs `collectstatic` and `migrate`) and then start gunicorn.

Your live portfolio will be at `https://<your-app-name>.onrender.com`.

## Notes

- **DEBUG must be `False`** in production — Render's environment variable
  overrides the `.env` default.
- **whitenoise** serves everything under `portfolio/static/` directly from
  gunicorn, no separate static file server needed.
- If you add more pages later, add a view + template + URL the same way
  `portfolio/views.py` and `portfolio/urls.py` already do it.


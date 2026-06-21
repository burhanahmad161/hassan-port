# Dynamic Portfolio Website — Django

A fully dynamic personal portfolio website built with Django MVT architecture. All content is database-driven with no hardcoded HTML data.

## Project Structure

```
portfolio/          ← Django project settings & urls
bio/                ← Bio app (name, job title, photo, description, contacts)
education/          ← Education app (degree, institution, years, GPA)
skills/             ← Skills app (categories + individual skills with levels)
experience/         ← Experience + Projects app
templates/          ← index.html (single-page portfolio)
static/
  css/style.css     ← All styles
  js/main.js        ← Scroll effects, mobile nav, animations
media/              ← Uploaded images (profile pic, project images)
```

## Apps & Models

| App | Models | Description |
|-----|--------|-------------|
| bio | Bio | Name, job title, profile picture, description, social links |
| education | Education | Degree, institution, years, GPA |
| skills | SkillCategory, Skill | Categorized skills with proficiency levels |
| experience | Experience, Project | Work/academic experience + projects with tech stack |

## Setup (Local)

```bash
# 1. Clone and enter project
git clone <your-repo-url>
cd portfolio

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Seed sample data (optional)
python seed_data.py

# 6. Run server
python manage.py runserver
```

Visit: http://127.0.0.1:8000
Admin: http://127.0.0.1:8000/admin (admin / admin123)

## Adding Your Own Data

1. Go to `/admin/` and log in
2. Edit **Bio** — add your name, photo, description, contacts
3. Add **Education** entries
4. Create **Skill Categories** then add **Skills** to each
5. Add **Experience** (work/academic) and **Projects**

## Deployment on Render (Recommended for Django)

> Netlify is for static sites. Render supports Python/Django natively.

1. Push code to GitHub
2. Go to [render.com](https://render.com) → New Web Service
3. Connect your GitHub repo
4. Set:
   - **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - **Start Command:** `gunicorn portfolio.wsgi:application`
5. Add environment variables:
   - `SECRET_KEY` = (generate a random string)
   - `DEBUG` = `False`
   - `ALLOWED_HOSTS` = `your-name.onrender.com`
6. Deploy → your URL will be `https://your-app.onrender.com`

### For Netlify Subdomain Requirement
If the assignment strictly requires `<studentid>.netlify.app`, use a **redirect**:
- Deploy Django to Render (free tier)
- Create a blank Netlify site
- Add a `_redirects` file: `/* https://your-app.onrender.com/:splat 301`
- This gives you a `<studentid>.netlify.app` URL that forwards to your Django app

## Django MVT Architecture

```
Browser Request
    ↓
URLs (portfolio/urls.py) → routes to view
    ↓
View (bio/views.py) → queries all models, builds context
    ↓
Template (templates/index.html) → renders with {{ variables }}
    ↓
Browser Response
```

## Assessment Checklist

- [x] Bio App with Model (name, job title, photo, description)
- [x] Education App with Model
- [x] Skills App with Model (categories + skills)
- [x] Experience/Projects App with Model
- [x] All data from database (zero hardcoded content in HTML)
- [x] Django Admin for all models
- [x] Responsive UI (mobile-friendly)
- [x] Separate app for each section
- [x] Each app has its own model(s)

# Blog Application — Setup Guide

## Project Structure

```
blog/
├── backend/          ← Django (Python) — the API server
│   ├── manage.py
│   ├── requirements.txt
│   ├── blog_project/ ← Django project settings & root URLs
│   └── posts/        ← Our blog app (models, views, serializers)
└── frontend/         ← React — the UI in the browser
    ├── package.json
    └── src/
```

---

## STEP 1 — Install PostgreSQL

1. Download PostgreSQL from https://www.postgresql.org/download/windows/
2. Install it (remember the password you set for the `postgres` user)
3. Open **pgAdmin** or **psql** and run:
   ```sql
   CREATE DATABASE blogdb;
   ```

---

## STEP 2 — Set Up the Django Backend

### 2a. Open a terminal and go to the backend folder
```
cd d:\blog\backend
```

### 2b. Create a Python virtual environment
A virtual environment keeps your packages isolated from other projects.
```
python -m venv venv
venv\Scripts\activate
```
You'll see `(venv)` in your terminal — that means it's active.

### 2c. Install all required packages
```
pip install -r requirements.txt
```

### 2d. Update your database password in settings.py
Open `backend/blog_project/settings.py` and find the DATABASES section:
```python
DATABASES = {
    'default': {
        'NAME': 'blogdb',
        'USER': 'postgres',
        'PASSWORD': 'yourpassword',  # ← Change this to YOUR PostgreSQL password
        ...
    }
}
```

### 2e. Run database migrations
Migrations create the tables in PostgreSQL based on our models.
```
python manage.py migrate
```

### 2f. Create a superuser (admin account)
This lets you access the Django admin panel at /admin
```
python manage.py createsuperuser
```

### 2g. Start the Django server
```
python manage.py runserver
```
The API is now running at: http://localhost:8000

---

## STEP 3 — Set Up the React Frontend

### 3a. Open a NEW terminal tab and go to the frontend folder
```
cd d:\blog\frontend
```

### 3b. Install Node.js packages
```
npm install
```

### 3c. Start the React development server
```
npm start
```
The React app opens in your browser at: http://localhost:3000

---

## API Endpoints

| Method | URL                     | Description                    | Auth Required |
|--------|-------------------------|--------------------------------|---------------|
| POST   | /api/auth/register/     | Create a new account           | No            |
| POST   | /api/auth/login/        | Login and get a token          | No            |
| POST   | /api/auth/logout/       | Logout (delete token)          | Yes           |
| GET    | /api/posts/             | List all posts (paginated)     | No            |
| POST   | /api/posts/             | Create a new post              | Yes           |
| GET    | /api/posts/1/           | Get a single post              | No            |
| PUT    | /api/posts/1/           | Update a post                  | Yes (owner)   |
| DELETE | /api/posts/1/           | Delete a post                  | Yes (owner)   |

## Swagger Documentation
Visit http://localhost:8000/swagger/ to see and test all API endpoints interactively.

## Django Admin Panel
Visit http://localhost:8000/admin/ and log in with your superuser credentials.

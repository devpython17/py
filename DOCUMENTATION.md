# Blog Application — Complete Documentation

---

## Table of Contents

1. [What This App Does](#1-what-this-app-does)
2. [Tech Stack](#2-tech-stack)
3. [Project Folder Structure](#3-project-folder-structure)
4. [How the Internet Works (Big Picture)](#4-how-the-internet-works-big-picture)
5. [Backend — Django (Complete Explanation)](#5-backend--django-complete-explanation)
6. [Frontend — React + Vite (Complete Explanation)](#6-frontend--react--vite-complete-explanation)
7. [How Login Works (Token System)](#7-how-login-works-token-system)
8. [How Every API Endpoint Works](#8-how-every-api-endpoint-works)
9. [How Frontend Talks to Backend](#9-how-frontend-talks-to-backend)
10. [Database — SQLite](#10-database--sqlite)
11. [Swagger — API Documentation](#11-swagger--api-documentation)
12. [How to Run the Project](#12-how-to-run-the-project)
13. [What Happens Step by Step When You Use the App](#13-what-happens-step-by-step-when-you-use-the-app)

---

## 1. What This App Does

This is a Blog Application where:

- **Anyone** can visit the site and read blog posts (no login needed)
- **Registered users** can log in and create blog posts
- **Authors** can edit or delete only their own posts (not other people's)
- Posts are shown **5 at a time** with Prev/Next buttons (pagination)
- The API is documented at **/swagger/** so you can test it without writing code

---

## 2. Tech Stack

| Layer | Technology | What It Does |
|---|---|---|
| Frontend | React + Vite | The UI the user sees in the browser |
| Backend | Django + Django REST Framework | The API server that handles logic |
| Database | SQLite | Stores all users and blog posts |
| Auth | DRF Token Auth | Proves who is logged in |
| API Docs | drf-spectacular | Auto-generates Swagger documentation |
| CORS | django-cors-headers | Lets React talk to Django |

---

## 3. Project Folder Structure

```
blog/
│
├── backend/                        ← Django project (Python)
│   ├── manage.py                   ← Django's command-line tool
│   ├── requirements.txt            ← List of Python packages to install
│   ├── db.sqlite3                  ← The database file (auto-created)
│   │
│   ├── blog_project/               ← Django "project" folder (global settings)
│   │   ├── __init__.py             ← Tells Python this is a package
│   │   ├── settings.py             ← All configuration (DB, apps, auth, etc.)
│   │   ├── urls.py                 ← Root URL routing (the front door)
│   │   └── wsgi.py                 ← Used when deploying to a real server
│   │
│   └── posts/                      ← Django "app" folder (our blog logic)
│       ├── __init__.py
│       ├── apps.py                 ← App configuration
│       ├── models.py               ← Defines the Post database table
│       ├── serializers.py          ← Converts Python objects ↔ JSON
│       ├── views.py                ← The actual logic for each API endpoint
│       ├── urls.py                 ← URL patterns for /api/posts/ etc.
│       ├── permissions.py          ← "Only the author can edit/delete"
│       ├── admin.py                ← Registers Post in the admin panel
│       └── migrations/             ← Auto-generated DB schema files
│           └── 0001_initial.py
│
└── frontend/                       ← React project (JavaScript)
    ├── index.html                  ← The single HTML page (Vite entry)
    ├── vite.config.js              ← Vite configuration
    ├── package.json                ← List of JS packages
    │
    └── src/
        ├── main.jsx                ← React entry point (mounts App into index.html)
        ├── App.jsx                 ← Sets up routing between pages
        ├── index.css               ← All styles for the entire app
        │
        ├── api/
        │   └── axios.js            ← Pre-configured HTTP client
        │
        ├── context/
        │   └── AuthContext.jsx     ← Global login state (user, login, logout)
        │
        ├── pages/
        │   ├── HomePage.jsx        ← Shows list of posts with pagination
        │   ├── LoginPage.jsx       ← Login form
        │   ├── RegisterPage.jsx    ← Register form
        │   └── PostFormPage.jsx    ← Create AND Edit post form (same component)
        │
        └── components/
            ├── Navbar.jsx          ← Top navigation bar
            ├── PostCard.jsx        ← Single blog post card
            └── Pagination.jsx      ← Prev / 1 / 2 / 3 / Next buttons
```

---

## 4. How the Internet Works (Big Picture)

```
[ Browser ]  ←→  [ React (port 5173) ]  ←→  [ Django (port 8000) ]  ←→  [ SQLite DB ]
```

- The **browser** shows React pages
- React talks to Django using **HTTP requests** (GET, POST, PUT, DELETE)
- Django reads/writes data from the **SQLite database**
- Django sends data back to React as **JSON**
- React shows that data on the screen

**What is JSON?**
JSON is just text formatted like this:
```json
{
  "id": 1,
  "title": "My First Post",
  "content": "Hello world!",
  "author_name": "Logesh",
  "created_at": "2026-06-18T07:00:00Z"
}
```
This is how the frontend and backend communicate.

---

## 5. Backend — Django (Complete Explanation)

### 5.1 What is Django?

Django is a Python framework for building web servers. It handles:
- Receiving HTTP requests from the browser/React
- Connecting to the database
- Returning responses (JSON in our case)

### 5.2 What is Django REST Framework (DRF)?

DRF is an add-on for Django that makes it easy to build REST APIs. A REST API is just a set of URLs that return JSON instead of HTML.

---

### 5.3 `manage.py` — Django's Command Tool

You never edit this file. You just run it:

```bash
python manage.py runserver       # Start the server
python manage.py migrate         # Create/update database tables
python manage.py makemigrations  # Generate migration files from models
python manage.py createsuperuser # Create admin account
```

---

### 5.4 `settings.py` — All Configuration

#### INSTALLED_APPS
```python
INSTALLED_APPS = [
    'django.contrib.admin',        # Admin panel at /admin/
    'django.contrib.auth',         # Built-in user login system
    ...
    'rest_framework',              # Enables REST API features
    'rest_framework.authtoken',    # Enables token-based login
    'corsheaders',                 # Allows React to call Django
    'drf_spectacular',             # Generates Swagger documentation
    'posts',                       # Our own blog app
]
```

Every app listed here gets "activated". If you don't list it, Django ignores it.

#### DATABASES
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',  # Creates this file automatically
    }
}
```
SQLite stores everything in a single file called `db.sqlite3`. No server needed.

#### REST_FRAMEWORK
```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 5,
}
```

- **TokenAuthentication** — users send a token (a long string) to prove who they are
- **IsAuthenticatedOrReadOnly** — GET requests are public, POST/PUT/DELETE need login
- **PageNumberPagination** — automatically splits results into pages of 5

#### CORS
```python
CORS_ALLOWED_ORIGINS = [
    'http://localhost:5173',  # Vite dev server
]
```

CORS (Cross-Origin Resource Sharing) is a browser security rule. By default, the browser blocks React (port 5173) from calling Django (port 8000) because they are on different ports. This setting tells Django to **allow** that connection.

---

### 5.5 `models.py` — The Database Table

```python
class Post(models.Model):
    title      = models.CharField(max_length=200)   # Short text, max 200 chars
    content    = models.TextField()                  # Long text, no limit
    author     = models.ForeignKey(User, ...)        # Link to a User
    created_at = models.DateTimeField(auto_now_add=True)  # Set once on creation
    updated_at = models.DateTimeField(auto_now=True)      # Updated every save
```

**What is a ForeignKey?**

It creates a relationship between two tables. Each Post has ONE author, and one User can have MANY posts. In the database, it stores the user's ID number.

```
posts table:               auth_user table:
| id | title       | author_id |    | id | username |
|----|-------------|-----------|    |----|----------|
| 1  | My Post     | 3         | →  | 3  | Logesh   |
| 2  | Another     | 3         |
```

**What are Migrations?**

When you change `models.py`, Django doesn't automatically change the database. You must run:
1. `python manage.py makemigrations` — creates a Python file describing what changed
2. `python manage.py migrate` — reads those files and actually changes the DB

---

### 5.6 `serializers.py` — Python ↔ JSON Converter

```python
class PostSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author_name', 'created_at', 'updated_at']
```

**Incoming JSON → Python object (for saving):**
React sends `{ "title": "My Post", "content": "Hello" }` → Serializer validates it → saves to DB

**Python object → JSON (for reading):**
DB returns a Post object → Serializer converts it → sends `{ "id": 1, "title": "My Post", ... }` to React

`source='author.username'` means: follow the ForeignKey to the User table, then get the `username` field. So instead of sending `author_id: 3`, it sends `author_name: "Logesh"`.

---

### 5.7 `permissions.py` — Who Can Do What

```python
class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True                          # Anyone can read
        return obj.author == request.user        # Only owner can edit/delete
```

DRF calls `has_object_permission()` automatically before every request that touches a specific post. If it returns `False`, DRF sends a `403 Forbidden` response and never reaches the view.

---

### 5.8 `views.py` — The Logic

#### Auth Views
```
POST /api/auth/register/ → RegisterView
POST /api/auth/login/    → LoginView
POST /api/auth/logout/   → LogoutView
```

- **RegisterView**: Validates data → creates User → creates Token → returns token
- **LoginView**: Calls `authenticate(username, password)` → if correct, returns token
- **LogoutView**: Deletes the token from DB → it becomes invalid forever

#### Post Views (DRF Generic Views)

```python
class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
```

`generics.ListCreateAPIView` is a DRF shortcut class. It automatically handles:
- `GET /api/posts/` → returns paginated list of posts
- `POST /api/posts/` → creates a new post

You don't write those two methods yourself — DRF gives them for free.

`perform_create(serializer)` is called just before saving a new post. We override it to inject `author=request.user` so the author is set automatically.

```python
class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
```

This handles:
- `GET /api/posts/1/` → returns one post
- `PUT /api/posts/1/` → updates a post
- `DELETE /api/posts/1/` → deletes a post

---

### 5.9 `urls.py` (posts) — API Routes

```python
path('auth/register/', views.RegisterView.as_view())
path('auth/login/',    views.LoginView.as_view())
path('auth/logout/',   views.LogoutView.as_view())
path('posts/',         views.PostListCreateView.as_view())
path('posts/<int:pk>/', views.PostDetailView.as_view())
```

`<int:pk>` is a URL parameter. When the URL is `/api/posts/5/`, Django captures `5` and passes it as `pk` to the view. The view then does `Post.objects.get(pk=5)` to find that specific post.

`.as_view()` converts a class-based view into a function that Django's URL system can call.

---

## 6. Frontend — React + Vite (Complete Explanation)

### 6.1 What is React?

React is a JavaScript library for building UIs. Instead of HTML + jQuery, you write **components** — small, reusable pieces of UI.

```jsx
function PostCard({ post }) {
    return (
        <div>
            <h3>{post.title}</h3>
            <p>{post.content}</p>
        </div>
    );
}
```

This `PostCard` component can be used anywhere: `<PostCard post={myPost} />`

### 6.2 What is Vite?

Vite is the build tool. It:
- Starts a fast dev server (`npm run dev`) at port 5173
- Transforms JSX (the HTML-like syntax) into regular JavaScript the browser understands
- Bundles everything into optimized files when you run `npm run build`

### 6.3 How React Renders the App

```
index.html  →  main.jsx  →  App.jsx  →  Pages & Components
```

1. Browser loads `index.html` (the only HTML file)
2. `index.html` loads `src/main.jsx` via `<script type="module">`
3. `main.jsx` mounts `<App />` into `<div id="root">`
4. `App.jsx` shows the right page based on the current URL

---

### 6.4 `App.jsx` — The Router

```jsx
<Routes>
    <Route path="/"         element={<HomePage />} />
    <Route path="/login"    element={<LoginPage />} />
    <Route path="/register" element={<RegisterPage />} />
    <Route path="/create"   element={<PostFormPage />} />
    <Route path="/edit/:id" element={<PostFormPage />} />
</Routes>
```

When the URL changes, React shows a different page **without reloading the browser**. This is called a Single Page Application (SPA).

`:id` in `/edit/:id` is a URL parameter. When you go to `/edit/5`, React captures `5` and the component can read it with `useParams()`.

---

### 6.5 `api/axios.js` — HTTP Client

```javascript
const api = axios.create({
    baseURL: 'http://localhost:8000/api',
});

api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Token ${token}`;
    }
    return config;
});
```

**Interceptor** = a function that runs before every request is sent.

Every time any component calls `api.get(...)` or `api.post(...)`:
1. The interceptor checks if a token is saved in localStorage
2. If yes, it adds `Authorization: Token abc123...` to the request headers
3. Django reads that header and knows who is making the request

---

### 6.6 `context/AuthContext.jsx` — Global Login State

**Problem:** Many components need to know who is logged in:
- `Navbar` → to show "Hi, Logesh" or "Login"
- `PostCard` → to show/hide Edit and Delete buttons
- `PostFormPage` → to redirect if not logged in

**Solution:** React Context — a "global variable" all components can read.

```jsx
const AuthContext = createContext();

export function AuthProvider({ children }) {
    const [user, setUser] = useState(null);

    const login = (userData, token) => {
        localStorage.setItem('token', token);
        localStorage.setItem('user', JSON.stringify(userData));
        setUser(userData);
    };

    const logout = () => {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        setUser(null);
    };

    return (
        <AuthContext.Provider value={{ user, login, logout }}>
            {children}
        </AuthContext.Provider>
    );
}
```

Any component calls `const { user, login, logout } = useAuth()` to access these.

**Why localStorage?** It persists across browser refreshes. If user logs in and refreshes the page, they're still logged in.

---

### 6.7 `pages/HomePage.jsx` — Main Page

```jsx
const [posts, setPosts]         = useState([]);   // The list of posts
const [currentPage, setCurrentPage] = useState(1);
const [totalPages, setTotalPages]   = useState(1);

useEffect(() => {
    fetchPosts(currentPage);
}, [currentPage]);    // Re-run when page number changes
```

**useState** — stores values that, when changed, cause the component to re-render.

**useEffect** — runs side effects (like API calls). The second argument `[currentPage]` means "only run this when `currentPage` changes."

```javascript
const res = await api.get(`/posts/?page=${page}`);
// DRF returns: { count: 12, next: "...", previous: null, results: [...] }
setPosts(res.data.results);
setTotalPages(Math.ceil(res.data.count / 5));
```

`Math.ceil(12 / 5) = 3` → 3 pages needed for 12 posts.

---

### 6.8 `components/PostCard.jsx` — Ownership Check

```jsx
const isOwner = currentUser && currentUser.username === post.author_name;

{isOwner && (
    <div>
        <button onClick={() => navigate(`/edit/${post.id}`)}>Edit</button>
        <button onClick={() => onDelete(post.id)}>Delete</button>
    </div>
)}
```

`isOwner` is `true` only if:
1. A user is logged in (`currentUser` is not null), AND
2. That user's username matches the post's `author_name`

If `isOwner` is `false`, the Edit/Delete buttons are not rendered at all.

---

### 6.9 `pages/PostFormPage.jsx` — Create AND Edit in One Component

```jsx
const { id } = useParams();   // id exists if URL is /edit/5, undefined if /create

useEffect(() => {
    if (id) {
        api.get(`/posts/${id}/`).then(res => {
            setForm({ title: res.data.title, content: res.data.content });
        });
    }
}, [id]);

const handleSubmit = async (e) => {
    if (id) {
        await api.put(`/posts/${id}/`, form);   // Editing: use PUT
    } else {
        await api.post('/posts/', form);          // Creating: use POST
    }
};
```

One component handles both create and edit. The difference is just whether `id` exists in the URL.

---

## 7. How Login Works (Token System)

### Step-by-step:

```
1. User fills in username + password and clicks Login

2. React sends POST /api/auth/login/ with:
   { "username": "logesh", "password": "mypassword" }

3. Django calls authenticate(username, password)
   → Checks the DB: is this username+password correct?

4. If correct, Django creates or finds a Token for this user
   Token looks like: "9a4f2c8b1e3d7f6a0c2b5e8d..."
   (a long random string stored in the authtoken_token table)

5. Django responds with:
   { "token": "9a4f2c8b1e3d7f6a0c2b5e8d...", "user": { "id": 1, "username": "logesh" } }

6. React saves both to localStorage:
   localStorage.token = "9a4f2c8b1e3d7f6a0c2b5e8d..."
   localStorage.user  = '{"id":1,"username":"logesh"}'

7. On every future request, axios interceptor adds:
   Header: Authorization: Token 9a4f2c8b1e3d7f6a0c2b5e8d...

8. Django reads that header, looks up the token in the DB,
   finds user "logesh", sets request.user = logesh

9. The view can now use request.user to know who is logged in

10. On Logout: Django deletes the token from the DB
    → Token is invalid, future requests with it get 401 Unauthorized
```

---

## 8. How Every API Endpoint Works

### POST `/api/auth/register/`
- Input: `{ username, email, password }`
- Creates a new user with hashed password
- Creates a token for that user
- Returns: `{ token, user }`

### POST `/api/auth/login/`
- Input: `{ username, password }`
- Verifies credentials
- Returns: `{ token, user }`
- Error: `401 Unauthorized` if wrong

### POST `/api/auth/logout/`
- Requires: `Authorization: Token ...` header
- Deletes the token from DB
- Returns: `{ message: "Logged out successfully" }`

### GET `/api/posts/`
- No auth required
- Returns paginated list:
```json
{
  "count": 12,
  "next": "http://localhost:8000/api/posts/?page=2",
  "previous": null,
  "results": [ { post1 }, { post2 }, ... ]
}
```

### POST `/api/posts/`
- Requires: login token
- Input: `{ title, content }`
- Author is set automatically from the token
- Returns: the created post with `201 Created`

### GET `/api/posts/1/`
- No auth required
- Returns: single post object

### PUT `/api/posts/1/`
- Requires: login token + must be the author
- Input: `{ title, content }`
- Returns: updated post
- Error: `403 Forbidden` if not the author

### DELETE `/api/posts/1/`
- Requires: login token + must be the author
- Returns: `204 No Content` (empty, success)
- Error: `403 Forbidden` if not the author

---

## 9. How Frontend Talks to Backend

```
React Component
      ↓  calls
api.get('/posts/')
      ↓  axios adds Authorization header automatically
HTTP GET http://localhost:8000/api/posts/
      ↓  request arrives at Django
Django urls.py matches → PostListCreateView
      ↓
DRF checks permissions → IsAuthenticatedOrReadOnly → allowed (GET is public)
      ↓
View runs: Post.objects.all()
      ↓
PostSerializer converts queryset to JSON
      ↓
PageNumberPagination wraps it: { count, next, previous, results }
      ↓
JSON response sent back to React
      ↓
React: setPosts(res.data.results)
      ↓
Component re-renders with new data shown on screen
```

---

## 10. Database — SQLite

SQLite is a database stored in a single file: `backend/db.sqlite3`

After running migrations, it contains these tables:

| Table | What it stores |
|---|---|
| `auth_user` | All registered users (username, hashed password, email) |
| `authtoken_token` | Login tokens — one per user |
| `posts_post` | All blog posts (title, content, author_id, dates) |
| `django_admin_log` | Admin panel activity log |
| `auth_permission` | Django's permission system |

You can view the database with a free tool like **DB Browser for SQLite**: https://sqlitebrowser.org/

---

## 11. Swagger — API Documentation

Visit **http://localhost:8000/swagger/** in your browser.

Swagger is an interactive page that:
- Lists every API endpoint
- Shows what input each endpoint expects
- Shows what response it returns
- Lets you **test the API directly** without writing any code

### How to test Login in Swagger:
1. Go to http://localhost:8000/swagger/
2. Find `POST /api/auth/login/`
3. Click "Try it out"
4. Enter `{ "username": "yourname", "password": "yourpassword" }`
5. Click Execute
6. See the token in the response

---

## 12. How to Run the Project

### Terminal 1 — Django Backend

```bash
cd d:\blog\backend
venv\Scripts\activate        # Activate virtual environment
python manage.py runserver   # Start on http://localhost:8000
```

### Terminal 2 — React Frontend

```bash
cd d:\blog\frontend
npm run dev                  # Start on http://localhost:5173
```

### URLs

| URL | What it is |
|---|---|
| http://localhost:5173 | React app (the blog) |
| http://localhost:8000/swagger/ | API documentation |
| http://localhost:8000/admin/ | Django admin panel |

### Create Admin Account (one time only)

```bash
python manage.py createsuperuser
```

Then log in at http://localhost:8000/admin/ to see all users and posts.

---

## 13. What Happens Step by Step When You Use the App

### Scenario: User visits home page

1. Browser opens http://localhost:5173
2. Vite serves `index.html`
3. `main.jsx` loads, mounts `<App />`
4. URL is `/` → `App.jsx` shows `<HomePage />`
5. `HomePage` runs `useEffect` → calls `api.get('/posts/?page=1')`
6. Django receives request → `PostListCreateView` → fetches posts → returns JSON
7. React sets `posts` state → component re-renders → posts appear on screen

### Scenario: User logs in

1. User clicks Login in Navbar → URL changes to `/login`
2. User types username + password → clicks Login
3. `LoginPage` calls `api.post('/auth/login/', { username, password })`
4. Django verifies → returns `{ token, user }`
5. `login(user, token)` saves them to localStorage and AuthContext
6. `navigate('/')` redirects to home page
7. Navbar re-renders → shows "Hi, Logesh" and Logout button
8. PostCards re-render → Edit/Delete appear on Logesh's posts

### Scenario: User creates a post

1. User clicks "+ New post" → URL changes to `/create`
2. `PostFormPage` renders with empty form (no id in URL)
3. User fills title and content → clicks Save
4. `api.post('/posts/', { title, content })` is called
5. Axios interceptor adds `Authorization: Token ...` header
6. Django: validates token → sets `request.user = Logesh` → saves post with `author = Logesh`
7. `navigate('/')` redirects home
8. New post appears at the top of the list

### Scenario: Someone tries to delete another user's post

1. User (Riya) tries `api.delete('/posts/1/')` where post 1 belongs to Logesh
2. Axios sends `Authorization: Token riya_token`
3. Django: finds post 1 → `post.author = Logesh` ≠ `request.user = Riya`
4. `IsOwnerOrReadOnly.has_object_permission()` returns `False`
5. Django sends `403 Forbidden`
6. React shows error: "Failed to delete. You can only delete your own posts."

---

*End of Documentation*

# Fada's Blog

A Django-powered blogging platform for sharing thoughts, ideas, experiences, and things I'm learning, building, and exploring.

The platform allows visitors to browse and read blog posts, create accounts, and interact with posts through like and unlike functionality. It also supports structured content formatting for an improved reading experience.

## Homepage Preview

![Fada's Blog Landing Page](landing_blog.jpeg)

### All Posts

![Fada's Blog Homepage](home_blog.jpeg)

### Individual Post

![Fada's Blog Post](post_blog.jpeg)

## Technology Stack

- **Backend:** Python, Django
- **Database:** PostgreSQL (Neon)
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Render
- **Application Server:** Gunicorn
- **Static File Serving:** WhiteNoise

## Features

### User Features

- User registration, login, and authentication
- Authorization and protected actions
- Secure logout functionality
- Browse and read blog posts
- Like and unlike posts without page reload
- View post like counts

### Content Presentation

- Dedicated landing page
- Structured content rendering
- Numbered list formatting
- Inline code formatting using backticks
- Responsive interface for different screen sizes

### Admin Features

- Blog post management through Django Admin
- User management through Django Admin

### Policies

- Privacy Policy
- Terms of Use

## Architecture

Fada's Blog follows Django's Model-Template-View (MTV) architecture.

- **Models:** Handle application data, including blog posts, users, and likes.
- **Views:** Process requests, handle authentication, retrieve posts, and manage like functionality.
- **Templates:** Render the user interface using Django templates.
- **Database:** PostgreSQL stores application data.
- **JavaScript:** Handles asynchronous like and unlike interactions without reloading the page.

### Architecture Diagram

```mermaid
flowchart TD
    A[Visitor / Browser] --> B[Django URLs]
    B --> C[Django Views]
    C --> D[Models]
    D --> E[(PostgreSQL)]
    C --> F[Templates]
    F --> A
    A --> G[JavaScript]
    G --> H[Like / Unlike Request]
    H --> B
    I[Django Admin] --> D
```

## Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/corni-codes/fadas-blog-django.git
cd fadas-blog-django
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root and add:

```env
SECRET_KEY=your-generated-secret-key
DEBUG=True
```

Generate your own Django secret key. Do not use production credentials.

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Run the Development Server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Deployment

The application is deployed on Render, with Neon PostgreSQL providing the production database.

## Project Status

**Status:** Live

The application is deployed and accessible online.

## Author

Developed by **corni-codes**.
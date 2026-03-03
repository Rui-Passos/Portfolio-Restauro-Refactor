Portfolio Restauro – Modular CMS (Refactor Version)

- Overview

This project is a modular Flask-based Portfolio CMS developed to manage and showcase restoration and conservation work.

It was built as a refactor of a previous monolithic version, focusing on improved architecture, separation of concerns, and scalability.

The application includes a full admin panel, dynamic content management, SEO implementation, and multi-image gallery support per project.
------------------------------------------------------------------------------------------------------------------------------------------

- Features

Public Website

Dynamic homepage with CMS-driven content

About, Education, Portfolio and Contact sections

Individual project detail pages

Multi-image gallery per project

Optional video integration

SEO-ready structure (meta tags, Open Graph, sitemap, robots.txt)

Clean UI with smooth scrolling and responsive layout


- Admin Panel

Authentication system

Create / Read / Update / Delete (CRUD) for projects

Cover image selection

Multiple gallery image upload

Dynamic site configuration (About, Education, Contacts, etc.)

Automatic file handling (upload + deletion)
-------------------------------------------------------------

- Tech Stack

Python 3.9+

Flask

Flask-SQLAlchemy

SQLite (development)

Jinja2

Bootstrap 5

HTML5 / CSS3

JavaScript (basic interactions)

Git (version control)

SSH-based GitHub deployment
-----------------------------------------------------------------------

- Project Structure (Modular Architecture)

portfolio-restauro/
│
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── models.py
│   ├── routes/
│   │   ├── public.py
│   │   ├── admin.py
│   │   └── auth.py
│   ├── utils/
│   │   ├── helpers.py
│   │   └── decorators.py
│
├── templates/
├── static/
├── instance/
├── wsgi.py
└── requirements.txt

This structure improves maintainability and avoids circular imports by isolating extensions and application factory logic.
----------------------------------------------------------------------------------------------------------------------------

- SEO Implementation

Dynamic <title> and meta description per page

Open Graph and Twitter cards

Canonical URLs

/robots.txt endpoint

Dynamically generated /sitemap.xml
--------------------------------------

-Database Models

Project

Title

Description

Category

Cover image

Optional video URL

- ProjectImage

Linked to Project (one-to-many)

Multiple gallery images per project

- SiteSettings

Dynamic content for homepage sections

Contact information

CV file reference
---------------------------------------
Running Locally

- Clone the repository:

git clone git@github.com:Rui-Passos/Portfolio-Restauro-Refactor.git
cd Portfolio-Restauro-Refactor

- Create virtual environment:

python3 -m venv .venv
source .venv/bin/activate

- Install dependencies:

pip install -r requirements.txt

- Run application:

flask --app wsgi run --debug

- Access:

http://127.0.0.1:5000
--------------------------------------------

- Learning Goals Behind This Project -

This project was built to:

Practice clean architecture with Flask

Implement a modular application factory pattern

Improve understanding of relational database modeling

Build a real-world CMS workflow

Strengthen frontend structure and UI organization

Implement basic SEO best practices

Improve Git and SSH workflow management

Future Improvements

Flask-Migrate integration

Image optimization & compression

Lazy loading enhancement

Production deployment (Docker / Render / VPS)

React frontend migration (experimental branch)

Author

Rui Passos
Frontend-focused developer transitioning from IT monitoring & systems support into full web development.

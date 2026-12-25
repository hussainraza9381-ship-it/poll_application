# Django Polls Application

Completed following the official Django tutorial (Parts 1 to 8).

## Setup

Install the required packages:

    python -m pip install -r requirements.txt

Apply database migrations:

    python manage.py migrate

Run the development server:

    python manage.py runserver

Then open http://127.0.0.1:8000/polls/ in your browser.

## Part 8: Django Debug Toolbar

This project includes Django Debug Toolbar (tutorial Part 8).
After installing the requirements and running the server, the
Debug Toolbar handle appears on the right side of the page.
Click it to see SQL queries, templates, static files and timing.
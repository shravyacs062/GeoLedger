"""Production WSGI entry point for Gunicorn and Render."""

from app import create_app


application = create_app()

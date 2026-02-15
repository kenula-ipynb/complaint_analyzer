# Django AI Complaint Analyzer

A Django-based web application that classifies customer complaints using AI and displays insights via a dashboard.

## Features
- Submit customer complaints via a web form
- AI-powered text classification (zero-shot)
- Stores complaints and predictions in a database
- Dashboard showing recent complaints and categories

## Tech Stack
- Python
- Django
- Hugging Face Transformers
- SQLite

## How It Works
1. User submits a complaint
2. AI model predicts the complaint category
3. Result is saved to the database
4. Dashboard displays recent complaints and insights

## Setup
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
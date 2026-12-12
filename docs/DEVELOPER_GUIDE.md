# Developer Guide

## Requirements
Python 3.10+ and internet access for the weather API.

## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python seed.py
python app.py
```
Open http://127.0.0.1:5000.

## Structure
- app.py: Flask routes, SQL access, validation, and API proxy.
- database/schema.sql: normalized schema and constraints.
- database/seed.sql: fictional starter records.
- database/queries.sql: JOIN, aggregate, and mutation examples.
- templates/index.html: page structure and forms.
- static/: CSS and browser-side weather interaction.
- docs/: design and guides.

## Deployment security
Before deployment, use an environment variable for the secret key, disable debug mode, add authentication and authorization, apply CSRF protection, and use HTTPS. Never commit real student data or credentials.

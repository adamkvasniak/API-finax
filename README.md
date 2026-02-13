# API Finax

Production-ready FastAPI base scaffold with:
- SQLAlchemy 2.0
- PostgreSQL
- Clean architecture folders (`core`, `db`, `models`, `schemas`, `services`, `api/routes`)
- `.env` configuration via `pydantic-settings`
- Dependency injection for DB sessions

## Quick start

1. Create and activate a virtualenv.
2. Install dependencies:
   ```bash
   pip install -e .
   ```
3. Copy env values:
   ```bash
   cp .env.example .env
   ```
4. Run the app:
   ```bash
   uvicorn app.main:app --reload
   ```

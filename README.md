# flowervase_backend_project — Dockerized

Quick notes to run the Django backend with Docker Compose.

Prerequisites
- Docker and Docker Compose installed.

Local dev (recommended)
1. Copy and edit environment file:

```bash
cp .env.example .env
# edit .env and set SECRET_KEY, API_TOKEN, POSTGRES_PASSWORD, etc.
```

2. Build and start (with Postgres)

```bash
docker compose up --build -d
```

3. View logs

```bash
docker compose logs -f web
```

Notes
- Media files are stored in a Docker volume (`media_data`) mounted at `/var/lib/media` in the container.
- The database can be either SQLite (default) or Postgres. To use Postgres, set `POSTGRES_DB`, `POSTGRES_USER`, and `POSTGRES_PASSWORD` in `.env` (compose provides a `db` service).
 - Media and static files are persisted to the host under the `./data` directory (mounted into the container at `/var/lib/media` and `/var/lib/static`). Create these folders before first run:

```bash
mkdir -p data/db data/media data/static
```
- API token (used by `AppTokenAuth`) should be set in `API_TOKEN` env.
- Static files are served with WhiteNoise; `STATICFILES_STORAGE` is set to `whitenoise.storage.CompressedManifestStaticFilesStorage` by default.

Production recommendations
- Run behind a reverse proxy (nginx) and use an external S3-compatible storage for media in production.
- Use a managed Postgres instance for reliability.
- Do not store secrets in repository; use a secrets manager or environment variables.

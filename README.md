# Python Docker Image Publishing with GitHub Actions

This project extends a Python testing workflow by containerising the application, running it alongside Redis with persistent storage, and publishing the image to GitHub Container Registry (GHCR).

## Project deliverables

- `Dockerfile`: builds a small, non-root Python application image.
- `docker-compose.yml`: starts the Python application and Redis together. Redis uses a named volume and AOF persistence so data survives container recreation.
- `.github/workflows/docker-publish.yml`: runs unit tests on pushes and pull requests, then builds and publishes the image to GHCR on pushes to `main`.

## Run locally

Requirements: Docker Engine and the Docker Compose plugin.

```bash
docker compose up --build
```

The application waits for Redis to become healthy, writes a sample key, reads it back, and exits. Redis data is stored in the named volume `redis_data`.

To stop the services:

```bash
docker compose down
```

To stop the services **without deleting Redis data**, use the command above. To deliberately remove the persisted data as well:

```bash
docker compose down -v
```

## Run tests locally

Python 3.12 or later:

```bash
python -m pip install -r requirements.txt
python -m unittest -v
```

## Build the image manually

```bash
docker build -t python-docker-redis-gh-actions:local .
docker run --rm python-docker-redis-gh-actions:local
```

The standalone container demonstrates the application image. The Compose setup supplies Redis and the `REDIS_HOST=redis` setting.

## GitHub Actions and GHCR

The workflow at `.github/workflows/docker-publish.yml`:

1. Checks out the repository and installs Python dependencies.
2. Runs the unit tests.
3. On pushes to `main` only, authenticates to GHCR using the automatically provided `GITHUB_TOKEN`.
4. Builds and pushes `ghcr.io/<github-owner>/python-docker-redis-gh-actions` with `latest` and commit-SHA tags.

The workflow grants only `contents: read` and `packages: write` permissions. No personal access token or hard-coded credential is required.

After the first successful publish, open the package in GitHub's **Packages** section. If you want anyone to pull the image without authenticating, change the package visibility to **Public** in its package settings.

Pull the published image with:

```bash
docker pull ghcr.io/<github-owner>/python-docker-redis-gh-actions:latest
```

Replace `<github-owner>` with the lowercase GitHub account or organisation name.

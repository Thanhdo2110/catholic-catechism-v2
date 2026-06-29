# Học Giáo Lý & Tìm Hiểu Kinh Thánh — Scaffold

Quick scaffold: React (Vite) frontend, Flask backend, MySQL, Docker Compose.

Run with Docker Compose:

```bash
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000/api
- MySQL: 3306 (user: catechism / catechismpw)

This is a starting point. Next steps: design full database schema, implement authentication flows, add CCC content and full Bible text (CGKPV), quizzes, flashcards, PWA, social login, admin panel and polish UI/UX.

OAuth configuration (Google / Facebook):

- Set environment variables for OAuth providers before running backend (example):

```bash
export GOOGLE_CLIENT_ID=...
export GOOGLE_CLIENT_SECRET=...
export FACEBOOK_CLIENT_ID=...
export FACEBOOK_CLIENT_SECRET=...
export FRONTEND_URL=http://localhost:3000
```

The backend exposes `/api/auth/google` and `/api/auth/facebook` to start social login flows. On successful login the backend redirects to the `FRONTEND_URL` with `?token=JWT`.

PWA: A basic `manifest.json` and `sw.js` are added under `frontend/public` and registered on load.

CI: A GitHub Actions workflow is included at `.github/workflows/ci.yml` that builds the frontend and installs backend dependencies on pushes and PRs to `main`.

Run locally with Docker Compose:

```bash
docker compose up --build
```

To enable OAuth social login, set the environment variables described above before starting the backend.

Importing content (CCC & Bible)

1) Prepare JSON files:

- CCC: array of objects with `para_number`, `text_vi`, `text_en`. See `db/samples/ccc_sample.json`.
- Bible: object with `books` array; each book has `name_vi`, `name_en`, `testament`, `book_order`, and `verses` array with `chapter`, `verse`, `text_vi`, `text_en`. See `db/samples/bible_sample.json`.

2) Run import scripts (from the project root):

```bash
# locally (virtualenv) or inside the backend container
python backend/scripts/import_ccc.py db/samples/ccc_sample.json
python backend/scripts/import_bible.py db/samples/bible_sample.json
```

Or with Docker Compose:

```bash
docker compose run --rm backend python backend/scripts/import_ccc.py db/samples/ccc_sample.json
docker compose run --rm backend python backend/scripts/import_bible.py db/samples/bible_sample.json
```

Production deploy (Docker images)

1) Build and push images to your registry (replace `your-registry`):

```bash
# build backend image
docker build -t your-registry/catechism-backend:latest -f backend/Dockerfile ./backend
# build frontend image
docker build -t your-registry/catechism-frontend:latest -f frontend/Dockerfile.prod ./frontend
docker push your-registry/catechism-backend:latest
docker push your-registry/catechism-frontend:latest
```

2) Quick production with docker compose (edit `.env.production` with secrets):

```bash
docker compose -f docker-compose.prod.yml up --build -d
```

3) Kubernetes (example manifests in `k8s/`):

```bash
# apply k8s manifests (after pushing images and adjusting image names)
kubectl apply -f k8s/mysql-deployment.yaml
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/frontend-deployment.yaml
```



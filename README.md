# TaleMitra (AI-Powered Personalized Storytelling Platform)

> **"Stories that feel like home."**

TaleMitra is an AI-powered storytelling companion for children (ages 3–12) and their parents. It creates safe, age-appropriate, beautifully narrated stories with synchronized text highlighting, recurring characters, and parent-guided controls.

---

## 🏗️ Monorepo Structure

```text
TeleMitra/
├── backend/            # FastAPI, SQLAlchemy, Celery, AI & TTS orchestration
│   ├── app/
│   │   ├── api/        # REST endpoints & API versioning
│   │   ├── core/       # Configuration & security settings
│   │   ├── db/         # Database engine, session, and models
│   │   ├── models/     # Database entities (User, Child, Story, Narrator, etc.)
│   │   ├── schemas/    # Pydantic validation schemas
│   │   ├── services/   # Business logic (AI generator, safety, TTS, recommendations)
│   │   └── workers/    # Celery background workers for audio/story generation
│   └── tests/          # Pytest unit and integration tests
├── frontend/           # Flutter Mobile Application (iOS & Android)
│   ├── lib/
│   │   ├── core/       # Design tokens, themes, routing (GoRouter), network (Dio)
│   │   └── features/   # Clean Architecture feature modules
│   │       ├── auth/           # Parent login & authentication
│   │       ├── onboarding/     # Child profile setup
│   │       ├── home/           # Child home feed & discovery
│   │       ├── story_create/   # Guided story creation wizard
│   │       ├── story_player/   # Audio player with synchronized text highlighting
│   │       ├── narrators/      # Narrators & custom voice recording
│   │       ├── library/        # History, favorites, downloaded stories
│   │       └── parent_mode/    # Protected Parent Dashboard & controls
├── docker/             # Local Docker Compose environment (Postgres, Redis, MinIO)
├── docs/               # Architecture diagrams and specifications
└── scripts/            # Database migrations and seed utilities
```

---

## 🚀 Quick Start (Local Development)

### 1. Start the Docker development stack

From the repository root, with Docker Desktop running:

```bash
cp -n docker/.env.example docker/.env
docker compose -f docker/docker-compose.yml --env-file docker/.env up -d --build
docker compose -f docker/docker-compose.yml --env-file docker/.env ps
```

The stack starts PostgreSQL, Redis, MinIO, an idempotent media bucket initializer, FastAPI and a Celery worker. Development service ports bind to `127.0.0.1`. The sample credentials are for local development only; never deploy this configuration as-is.

- API Docs: [http://localhost:8000/api/v1/docs](http://localhost:8000/api/v1/docs)
- Health Check: [http://localhost:8000/health](http://localhost:8000/health)
- MinIO Console: [http://localhost:9001](http://localhost:9001)

`/health` checks API process liveness only, not the availability of external dependencies.

### 2. Alternative: Run the backend locally

If you prefer running FastAPI outside Docker, start only the dependencies and worker first, then use Python 3.11:

```bash
cp -n docker/.env.example docker/.env
docker compose -f docker/docker-compose.yml --env-file docker/.env up -d --build postgres redis minio-init worker
cd backend
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
uvicorn app.main:app --reload --port 8000
```

Local backend configuration uses `localhost` for service hostnames, while `docker/.env` uses Docker service names. Explicit `DATABASE_URL`, `CELERY_BROKER_URL` and `CELERY_RESULT_BACKEND` overrides are supported. Keep local and container credentials consistent. Set a randomly generated `SECRET_KEY` before enabling authentication; production settings reject debug mode, wildcard CORS and known development credentials.

Google Gemini is the selected story generation provider. `GEMINI_API_KEY` and `GEMINI_MODEL` are optional until Step 3. Add a newly generated API key only to the private server-side `.env` when the integration is ready. Never put it in Flutter, Git, or logs. TTS provider integration is still pending.

### 3. Run Frontend (Flutter)

From the repository root, run the scaffold script once when native projects are missing. It generates Android/iOS in a temporary directory, copies only missing platform projects and metadata, and preserves the existing Dart files and pubspec. The organization ID is `com.acevertix` and the app identifier is `com.acevertix.talemitra`.

```bash
bash scripts/init_mobile.sh
cd frontend
flutter pub get
flutter run
```

### 4. Run baseline tests

```bash
# From backend/ with the Python 3.11 virtual environment activated:
python -m pytest tests/unit tests/integration
# Opt in once local Postgres, Redis, MinIO and Celery are running:
TALEMITRA_RUN_INFRA_TESTS=1 python -m pytest tests/integration/test_infrastructure.py
```

Alternatively test inside the running Compose backend: `docker compose -f docker/docker-compose.yml --env-file docker/.env exec backend python -m pytest tests/unit tests/integration` from the repository root. Add `-e TALEMITRA_RUN_INFRA_TESTS=1` before `backend` to include live infrastructure checks.

```bash
# From frontend/:
flutter analyze
flutter test
```

**Foundation status:** The source/configuration fixes and baseline tests are present; full runtime verification is pending. See `TASK.md` for the exact environment blockers and checks already performed. The parent route redirects to welcome until authentication is implemented in Step 2.

---

## 📋 Development Roadmap
- [ ] **Step 1: Workspace & Project Scaffolding** (Step 1A stabilization and runtime verification in progress)
- [ ] **Step 2: Database Models & Parent/Child Auth** (SQLAlchemy, Alembic, JWT, PIN)
- [ ] **Step 3: AI Story Generation & Safety Pipeline** (StoryPlanner, Safety Filters)
- [ ] **Step 4: TTS & Chapter Audio Sync Pipeline** (Audio synthesis, word-level alignment)
- [ ] **Step 5: Recommendation Engine** (Age, genre, mood scoring)
- [ ] **Step 6: Flutter Child Experience** (Home, Wizard, Audio Player with sync text)
- [ ] **Step 7: Flutter Parent Mode** (Protected PIN gate, dashboard, voice recorder)
- [ ] **Step 8: Production Hardening & Deployment**

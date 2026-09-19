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

### 1. Start Infrastructure (PostgreSQL, Redis, MinIO)
```bash
cd docker
cp .env.example .env
docker compose up -d postgres redis minio
```

### 2. Run Backend (FastAPI)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
- API Docs: [http://localhost:8000/api/v1/docs](http://localhost:8000/api/v1/docs)
- Health Check: [http://localhost:8000/health](http://localhost:8000/health)

### 3. Run Frontend (Flutter)
```bash
cd frontend
flutter pub get
flutter run
```

---

## 📋 Development Roadmap
- [x] **Step 1: Workspace & Project Scaffolding** (Folders, Docker, Config, Themes)
- [ ] **Step 2: Database Models & Parent/Child Auth** (SQLAlchemy, Alembic, JWT, PIN)
- [ ] **Step 3: AI Story Generation & Safety Pipeline** (StoryPlanner, Safety Filters)
- [ ] **Step 4: TTS & Chapter Audio Sync Pipeline** (Audio synthesis, word-level alignment)
- [ ] **Step 5: Recommendation Engine** (Age, genre, mood scoring)
- [ ] **Step 6: Flutter Child Experience** (Home, Wizard, Audio Player with sync text)
- [ ] **Step 7: Flutter Parent Mode** (Protected PIN gate, dashboard, voice recorder)
- [ ] **Step 8: Production Hardening & Deployment**
